import { errorResponse, jsonResponse, logJson, type WorkerEnv } from './env';
import {
  checkRateLimit,
  extractExtension,
  getClientIp,
  hashIp,
  isIpBanned,
  isPasscodeEnabled,
  isValidSyncKey,
  randomSyncKey,
  randomTokenHex,
  recordRateLimit,
  sha256Hex,
  timingSafeEqual,
  validateUploadFiles,
  verifyAdminToken,
  verifyPasscode,
  verifyTurnstile,
} from './security';
import {
  buildContentDisposition,
  checkUploadQuota,
  deleteR2KeysAndDecrementQuota,
  getMimeType,
  getQuotaStatus,
  persistUploadWithRollback,
  sanitizeFilename,
  type StoredFileMeta,
} from './storage';
import { notifyWebhook } from './webhook';

const VALID_CATEGORIES = new Set(['stem-cs', 'stem-math', 'lang', 'guide']);
const VALID_ARCHETYPES = new Set(['stem', 'language', 'guide']);
const VALID_REPORT_TYPES = new Set(['course', 'chapter', 'upload', 'comment']);
const VALID_ADMIN_ITEM_TYPES = new Set(['course', 'chapter', 'upload', 'comment', 'report']);
const PUBLIC_READ_HEADERS: Record<string, string> = {
  'Access-Control-Allow-Origin': '*',
  'X-Robots-Tag': 'all',
};
const ADMIN_HEADERS: Record<string, string> = {
  'X-Robots-Tag': 'noindex, nofollow',
};

function asHeadResponse(resp: Response): Response {
  return new Response(null, {
    status: resp.status,
    statusText: resp.statusText,
    headers: resp.headers,
  });
}

function cleanString(value: unknown, maxLen: number): string {
  if (typeof value !== 'string') {
    return '';
  }
  return value.trim().slice(0, maxLen);
}

function defaultArchetype(category: string): string {
  if (category === 'lang') return 'language';
  if (category === 'guide') return 'guide';
  return 'stem';
}

function slugifyCode(code: string): string {
  const slug = code
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 24);
  return slug || 'course';
}

async function readJsonBody(request: Request): Promise<Record<string, unknown> | null> {
  try {
    const parsed = await request.json();
    if (parsed && typeof parsed === 'object' && !Array.isArray(parsed)) {
      return parsed as Record<string, unknown>;
    }
    return null;
  } catch {
    return null;
  }
}

function extractTurnstileToken(body: Record<string, unknown>): string {
  return (
    cleanString(body['cf-turnstile-response'], 4096) ||
    cleanString(body.turnstileToken, 4096)
  );
}

function isFileEntry(entry: unknown): entry is File {
  return (
    typeof entry === 'object' &&
    entry !== null &&
    'name' in entry &&
    'size' in entry &&
    'arrayBuffer' in entry &&
    typeof (entry as File).arrayBuffer === 'function'
  );
}

interface SyncStoreShape {
  lectures: Record<string, Record<string, unknown>>;
  practice: Record<string, Record<string, unknown>>;
  lastLecture: Record<string, unknown> | null;
  [key: string]: unknown;
}

function normalizeSyncPayload(raw: unknown): SyncStoreShape {
  const obj = raw && typeof raw === 'object' && !Array.isArray(raw)
    ? (raw as Record<string, unknown>)
    : {};
  const lectures =
    obj.lectures && typeof obj.lectures === 'object' && !Array.isArray(obj.lectures)
      ? (obj.lectures as Record<string, Record<string, unknown>>)
      : {};
  const practice =
    obj.practice && typeof obj.practice === 'object' && !Array.isArray(obj.practice)
      ? (obj.practice as Record<string, Record<string, unknown>>)
      : {};
  const lastLecture =
    obj.lastLecture && typeof obj.lastLecture === 'object' && !Array.isArray(obj.lastLecture)
      ? (obj.lastLecture as Record<string, unknown>)
      : null;

  return {
    ...obj,
    lectures,
    practice,
    lastLecture,
  };
}

function entryTimestamp(entry: unknown): number {
  if (!entry || typeof entry !== 'object') return 0;
  const rec = entry as Record<string, unknown>;
  const ts = Number(rec.updatedAt ?? rec.lastReviewedAt ?? 0);
  return Number.isFinite(ts) ? ts : 0;
}

function mergeTimestampMaps(
  existingMap: Record<string, Record<string, unknown>>,
  incomingMap: Record<string, Record<string, unknown>>,
): Record<string, Record<string, unknown>> {
  const merged: Record<string, Record<string, unknown>> = { ...existingMap };
  for (const [key, incVal] of Object.entries(incomingMap)) {
    if (!incVal || typeof incVal !== 'object') continue;
    const prevVal = merged[key];
    if (!prevVal || entryTimestamp(incVal) >= entryTimestamp(prevVal)) {
      merged[key] = incVal;
    }
  }
  return merged;
}

function mergeSyncPayloads(
  existingRaw: unknown,
  existingUpdatedAt: number,
  incomingRaw: unknown,
  incomingUpdatedAt: number,
): { payload: SyncStoreShape; updatedAt: number } {
  const existing = normalizeSyncPayload(existingRaw);
  const incoming = normalizeSyncPayload(incomingRaw);

  const base = incomingUpdatedAt >= existingUpdatedAt ? { ...existing, ...incoming } : { ...incoming, ...existing };
  const lectures = mergeTimestampMaps(existing.lectures, incoming.lectures);
  const practice = mergeTimestampMaps(existing.practice, incoming.practice);

  let lastLecture = existing.lastLecture;
  if (!lastLecture) {
    lastLecture = incoming.lastLecture;
  } else if (incoming.lastLecture && entryTimestamp(incoming.lastLecture) >= entryTimestamp(lastLecture)) {
    lastLecture = incoming.lastLecture;
  }

  let maxItemTs = 0;
  for (const item of [...Object.values(lectures), ...Object.values(practice)]) {
    const ts = entryTimestamp(item);
    if (ts > maxItemTs) maxItemTs = ts;
  }
  const lastTs = entryTimestamp(lastLecture);
  if (lastTs > maxItemTs) maxItemTs = lastTs;

  return {
    payload: {
      ...base,
      lectures,
      practice,
      lastLecture,
    },
    updatedAt: Math.max(existingUpdatedAt, incomingUpdatedAt, maxItemTs),
  };
}

async function handleHealth(env: WorkerEnv): Promise<Response> {
  const [quota, passcodeEnabled] = await Promise.all([
    getQuotaStatus(env.DB, env),
    isPasscodeEnabled(env.DB),
  ]);
  return jsonResponse(
    {
      ok: true,
      online: true,
      turnstileSiteKey: env.TURNSTILE_SITE_KEY || '',
      passcodeEnabled,
      uploadsPaused: quota.uploadsPaused,
      quota,
    },
    200,
    PUBLIC_READ_HEADERS,
  );
}

async function handleGetCourses(env: WorkerEnv): Promise<Response> {
  const result = await env.DB
    .prepare(
      `SELECT id, code, name_zh, name_en, category, archetype, term, school, status, summary, author, reviewed, created_at
       FROM dynamic_courses
       ORDER BY created_at DESC`,
    )
    .all();
  return jsonResponse(
    {
      ok: true,
      courses: result.results || [],
    },
    200,
    PUBLIC_READ_HEADERS,
  );
}

async function handleCreateCourse(
  request: Request,
  env: WorkerEnv,
  ctx: ExecutionContext,
): Promise<Response> {
  const body = await readJsonBody(request);
  if (!body) {
    return errorResponse('Invalid JSON payload', 400);
  }

  const clientIp = getClientIp(request);
  const ipHash = await hashIp(clientIp, env);

  if (await isIpBanned(env.DB, ipHash)) {
    return errorResponse('IP address is banned from posting', 403, { code: 'IP_BANNED' });
  }

  const turnstile = await verifyTurnstile({
    token: extractTurnstileToken(body),
    ip: clientIp,
    expectedAction: 'create_course',
    env,
  });
  if (!turnstile.ok) {
    return errorResponse(turnstile.error || 'Turnstile verification failed', 403, {
      code: 'TURNSTILE_FAILED',
    });
  }

  if (await isPasscodeEnabled(env.DB)) {
    const passcodeOk = await verifyPasscode(cleanString(body.passcode, 128), env);
    if (!passcodeOk) {
      return errorResponse('Class passcode required or invalid', 403, {
        code: 'PASSCODE_REQUIRED',
      });
    }
  }

  const rl = await checkRateLimit(env.DB, ipHash, 'create_course');
  if (!rl.allowed) {
    return jsonResponse(
      { ok: false, error: 'Course creation rate limit exceeded (max 2 per 24h)', code: 'RATE_LIMITED' },
      429,
      { 'Retry-After': String(rl.retryAfterSeconds) },
    );
  }

  const code = cleanString(body.code, 32);
  const nameZh = cleanString(body.name_zh, 80);
  const nameEn = cleanString(body.name_en, 120);
  const category = cleanString(body.category, 32);
  const rawArchetype = cleanString(body.archetype, 32);
  const archetype = VALID_ARCHETYPES.has(rawArchetype) ? rawArchetype : defaultArchetype(category);
  const term = cleanString(body.term, 32) || '2026-2027';
  const school = cleanString(body.school, 32) || 'LUT';
  const summary = cleanString(body.summary, 400);
  const author = cleanString(body.author, 40) || '匿名同学';

  if (code.length < 2 || nameZh.length < 2 || !VALID_CATEGORIES.has(category)) {
    return errorResponse('Missing or invalid course fields (code, name_zh, category)', 400);
  }

  const id = `dyn-${slugifyCode(code)}-${randomTokenHex(3)}`;
  const createdAt = new Date().toISOString();

  await env.DB
    .prepare(
      `INSERT INTO dynamic_courses
       (id, code, name_zh, name_en, category, archetype, term, school, status, summary, author, ip_hash, reviewed, created_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'active', ?, ?, ?, 0, ?)`,
    )
    .bind(id, code, nameZh, nameEn, category, archetype, term, school, summary, author, ipHash, createdAt)
    .run();

  await recordRateLimit(env.DB, ipHash, 'create_course');

  notifyWebhook(env, ctx, {
    type: 'new_course',
    id,
    summary: `${code} · ${nameZh} (${school})`,
    meta: { category, author },
  });

  logJson('info', 'course_created', { id, code, category, ipHash });

  return jsonResponse(
    {
      ok: true,
      course: {
        id,
        code,
        name_zh: nameZh,
        name_en: nameEn,
        category,
        archetype,
        term,
        school,
        status: 'active',
        summary,
        author,
        reviewed: 0,
        created_at: createdAt,
      },
    },
    201,
  );
}

async function handleGetCourseCommunity(env: WorkerEnv, courseId: string): Promise<Response> {
  const [courseRow, chaptersRes, uploadsRes] = await Promise.all([
    env.DB
      .prepare(
        `SELECT id, code, name_zh, name_en, category, archetype, term, school, status, summary, author, reviewed, created_at
         FROM dynamic_courses WHERE id = ? LIMIT 1`,
      )
      .bind(courseId)
      .first(),
    env.DB
      .prepare(
        `SELECT id, course_id, chapter, title, tldr, body_md, author, reviewed, created_at
         FROM dynamic_chapters WHERE course_id = ? ORDER BY created_at DESC`,
      )
      .bind(courseId)
      .all(),
    env.DB
      .prepare(
        `SELECT id, course_id, chapter, title, tldr, body_md, author, files_json, total_bytes, reviewed, created_at
         FROM uploads WHERE course_id = ? ORDER BY created_at DESC`,
      )
      .bind(courseId)
      .all(),
  ]);

  const uploads = (uploadsRes.results || []).map((row) => {
    const rec = row as Record<string, unknown>;
    let files: StoredFileMeta[] = [];
    try {
      files = JSON.parse(String(rec.files_json || '[]')) as StoredFileMeta[];
    } catch {
      files = [];
    }
    return {
      id: rec.id,
      course_id: rec.course_id,
      chapter: rec.chapter,
      title: rec.title,
      tldr: rec.tldr,
      body_md: rec.body_md,
      author: rec.author,
      files,
      total_bytes: rec.total_bytes,
      reviewed: rec.reviewed,
      created_at: rec.created_at,
    };
  });

  return jsonResponse(
    {
      ok: true,
      courseId,
      course: courseRow ?? null,
      chapters: chaptersRes.results || [],
      uploads,
    },
    200,
    PUBLIC_READ_HEADERS,
  );
}

async function handleCreateUpload(
  request: Request,
  env: WorkerEnv,
  ctx: ExecutionContext,
): Promise<Response> {
  const contentType = request.headers.get('Content-Type') || '';
  if (!contentType.includes('multipart/form-data')) {
    return errorResponse('Expected multipart/form-data', 400);
  }

  let form: FormData;
  try {
    form = await request.formData();
  } catch {
    return errorResponse('Invalid multipart form data', 400);
  }

  const clientIp = getClientIp(request);
  const ipHash = await hashIp(clientIp, env);

  if (await isIpBanned(env.DB, ipHash)) {
    return errorResponse('IP address is banned from uploading', 403, { code: 'IP_BANNED' });
  }

  const turnstileToken =
    cleanString(form.get('cf-turnstile-response'), 4096) ||
    cleanString(form.get('turnstileToken'), 4096);

  const turnstile = await verifyTurnstile({
    token: turnstileToken,
    ip: clientIp,
    expectedAction: 'upload_note',
    env,
  });
  if (!turnstile.ok) {
    return errorResponse(turnstile.error || 'Turnstile verification failed', 403, {
      code: 'TURNSTILE_FAILED',
    });
  }

  if (await isPasscodeEnabled(env.DB)) {
    const passcodeOk = await verifyPasscode(cleanString(form.get('passcode'), 128), env);
    if (!passcodeOk) {
      return errorResponse('Class passcode required or invalid', 403, {
        code: 'PASSCODE_REQUIRED',
      });
    }
  }

  const rl = await checkRateLimit(env.DB, ipHash, 'upload_note');
  if (!rl.allowed) {
    return jsonResponse(
      { ok: false, error: 'Upload rate limit exceeded (max 5 per hour)', code: 'RATE_LIMITED' },
      429,
      { 'Retry-After': String(rl.retryAfterSeconds) },
    );
  }

  const courseId = cleanString(form.get('course_id'), 64);
  const chapter =
    cleanString(form.get('chapter'), 100) ||
    cleanString(form.get('new_chapter'), 100) ||
    cleanString(form.get('existing_chapter'), 100);
  const rawTitle = cleanString(form.get('title'), 120) || cleanString(form.get('note_title'), 120);
  const tldr = cleanString(form.get('tldr'), 160);
  const bodyMd = cleanString(form.get('body_md'), 30_000) || cleanString(form.get('note_body'), 30_000);
  const author = cleanString(form.get('author'), 40) || '匿名同学';

  const rawEntries = [...form.getAll('files'), ...form.getAll('file')];
  const files = rawEntries.filter((entry): entry is File => isFileEntry(entry) && Boolean(entry.name));

  if (!courseId || !chapter) {
    return errorResponse('Missing required fields: course_id and chapter', 400);
  }
  if (files.length === 0 && bodyMd.length === 0) {
    return errorResponse('Provide at least one file or non-empty note content', 400);
  }

  const title = rawTitle || (files[0] ? `${chapter} · ${sanitizeFilename(files[0].name)}` : chapter);

  const fileCheck = validateUploadFiles(files, env);
  if (!fileCheck.ok) {
    return errorResponse(fileCheck.error || 'Invalid upload files', 400, {
      code: 'INVALID_FILES',
    });
  }

  const quotaCheck = await checkUploadQuota(env.DB, env, fileCheck.totalBytes);
  if (!quotaCheck.ok) {
    return errorResponse(quotaCheck.error || 'Storage quota exceeded', 507, {
      code: quotaCheck.code,
      uploadsPaused: true,
      quota: quotaCheck.quota,
    });
  }

  const uploadId = `up-${randomTokenHex(8)}`;
  const { filesMeta, createdAt } = await persistUploadWithRollback({
    db: env.DB,
    bucket: env.BUCKET,
    uploadId,
    courseId,
    chapter,
    title,
    tldr,
    bodyMd,
    author,
    ipHash,
    files,
    totalBytes: fileCheck.totalBytes,
  });

  await recordRateLimit(env.DB, ipHash, 'upload_note');

  notifyWebhook(env, ctx, {
    type: 'new_upload',
    id: uploadId,
    summary: `[${courseId}] ${title} (${filesMeta.length} files, ${fileCheck.totalBytes} B)`,
    meta: { courseId, chapter, author, fileCount: filesMeta.length },
  });

  logJson('info', 'upload_created', {
    uploadId,
    courseId,
    fileCount: filesMeta.length,
    totalBytes: fileCheck.totalBytes,
    ipHash,
  });

  return jsonResponse(
    {
      ok: true,
      upload: {
        id: uploadId,
        course_id: courseId,
        chapter,
        title,
        tldr,
        body_md: bodyMd,
        author,
        files: filesMeta,
        total_bytes: fileCheck.totalBytes,
        created_at: createdAt,
      },
    },
    201,
  );
}

async function handleGetFile(
  env: WorkerEnv,
  rawEncodedKey: string,
  headOnly = false,
): Promise<Response> {
  if (!rawEncodedKey) {
    return errorResponse('Missing file key', 400);
  }

  let key: string;
  try {
    key = rawEncodedKey
      .split('/')
      .map((seg) => decodeURIComponent(seg))
      .join('/');
  } catch {
    return errorResponse('Malformed file key', 400);
  }

  if (!key || key.startsWith('/') || key.includes('..') || key.includes('\\')) {
    return errorResponse('Invalid file key', 400);
  }

  const obj = headOnly
    ? typeof env.BUCKET.head === 'function'
      ? await env.BUCKET.head(key)
      : await env.BUCKET.get(key)
    : await env.BUCKET.get(key);
  if (!obj) {
    return errorResponse('File not found', 404);
  }

  const leafName = sanitizeFilename(key);
  const ext = extractExtension(leafName);
  const contentType = getMimeType(ext);
  const contentDisposition = buildContentDisposition(leafName, ext);

  const headers: Record<string, string> = {
    'Content-Type': contentType,
    'Content-Disposition': contentDisposition,
    'X-Content-Type-Options': 'nosniff',
    'Content-Security-Policy': 'sandbox',
    'Cache-Control': 'public, max-age=31536000, immutable',
    'Accept-Ranges': 'bytes',
    ...PUBLIC_READ_HEADERS,
  };
  if (typeof obj.size === 'number' && Number.isFinite(obj.size)) {
    headers['Content-Length'] = String(obj.size);
  }

  if (headOnly) {
    const maybeBody = (obj as Partial<R2ObjectBody>).body;
    if (maybeBody && typeof maybeBody.cancel === 'function') {
      void maybeBody.cancel();
    }
    return new Response(null, { status: 200, headers });
  }

  return new Response((obj as R2ObjectBody).body, { status: 200, headers });
}

async function handleGetComments(request: Request, env: WorkerEnv): Promise<Response> {
  const url = new URL(request.url);
  const target = cleanString(url.searchParams.get('target'), 160);
  if (!target) {
    return errorResponse('Missing target query parameter', 400);
  }

  const res = await env.DB
    .prepare(
      `SELECT id, target_key, parent_id, quote_author, quote_snippet, author, body, reviewed, created_at
       FROM comments
       WHERE target_key = ?
       ORDER BY created_at ASC`,
    )
    .bind(target)
    .all();

  return jsonResponse(
    {
      ok: true,
      target,
      comments: res.results || [],
    },
    200,
    PUBLIC_READ_HEADERS,
  );
}

async function handleCreateComment(request: Request, env: WorkerEnv): Promise<Response> {
  const body = await readJsonBody(request);
  if (!body) {
    return errorResponse('Invalid JSON payload', 400);
  }

  const clientIp = getClientIp(request);
  const ipHash = await hashIp(clientIp, env);

  if (await isIpBanned(env.DB, ipHash)) {
    return errorResponse('IP address is banned from commenting', 403, { code: 'IP_BANNED' });
  }

  const turnstile = await verifyTurnstile({
    token: extractTurnstileToken(body),
    ip: clientIp,
    expectedAction: 'post_comment',
    env,
  });
  if (!turnstile.ok) {
    return errorResponse(turnstile.error || 'Turnstile verification failed', 403, {
      code: 'TURNSTILE_FAILED',
    });
  }

  if (await isPasscodeEnabled(env.DB)) {
    const passcodeOk = await verifyPasscode(cleanString(body.passcode, 128), env);
    if (!passcodeOk) {
      return errorResponse('Class passcode required or invalid', 403, {
        code: 'PASSCODE_REQUIRED',
      });
    }
  }

  const rl = await checkRateLimit(env.DB, ipHash, 'post_comment');
  if (!rl.allowed) {
    return jsonResponse(
      { ok: false, error: 'Comment rate limit exceeded (max 20 per hour)', code: 'RATE_LIMITED' },
      429,
      { 'Retry-After': String(rl.retryAfterSeconds) },
    );
  }

  const targetKey = cleanString(body.target_key, 160) || cleanString(body.target, 160);
  const commentBody = cleanString(body.body, 2000);
  const author = cleanString(body.author, 40) || '匿名同学';
  const parentId = cleanString(body.parent_id, 64);
  const quoteAuthor = cleanString(body.quote_author, 40);
  const quoteSnippet = cleanString(body.quote_snippet, 200);

  if (!targetKey || !commentBody) {
    return errorResponse('Missing required fields: target_key and body', 400);
  }

  const id = `cmt-${randomTokenHex(8)}`;
  const deleteToken = randomTokenHex(24);
  const deleteTokenHash = await sha256Hex(deleteToken);
  const createdAt = new Date().toISOString();

  await env.DB
    .prepare(
      `INSERT INTO comments
       (id, target_key, parent_id, quote_author, quote_snippet, author, body, delete_token_hash, ip_hash, reviewed, created_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 0, ?)`,
    )
    .bind(
      id,
      targetKey,
      parentId,
      quoteAuthor,
      quoteSnippet,
      author,
      commentBody,
      deleteTokenHash,
      ipHash,
      createdAt,
    )
    .run();

  await recordRateLimit(env.DB, ipHash, 'post_comment');
  logJson('info', 'comment_created', { id, targetKey, ipHash });

  return jsonResponse(
    {
      ok: true,
      comment: {
        id,
        target_key: targetKey,
        parent_id: parentId,
        quote_author: quoteAuthor,
        quote_snippet: quoteSnippet,
        author,
        body: commentBody,
        reviewed: 0,
        created_at: createdAt,
      },
      deleteToken,
    },
    201,
  );
}

async function handleDeleteComment(
  request: Request,
  env: WorkerEnv,
  commentId: string,
): Promise<Response> {
  const row = await env.DB
    .prepare('SELECT id, delete_token_hash FROM comments WHERE id = ? LIMIT 1')
    .bind(commentId)
    .first<{ id: string; delete_token_hash: string }>();

  if (!row) {
    return errorResponse('Comment not found', 404);
  }

  const isAdmin = await verifyAdminToken(request, env);
  if (!isAdmin) {
    const token = (request.headers.get('X-Delete-Token') || '').trim();
    if (!token) {
      return errorResponse('Missing X-Delete-Token header', 403);
    }
    const providedHash = await sha256Hex(token);
    const valid = await timingSafeEqual(providedHash, row.delete_token_hash);
    if (!valid) {
      return errorResponse('Invalid delete token', 403);
    }
  }

  await env.DB.prepare('DELETE FROM comments WHERE id = ?').bind(commentId).run();
  logJson('info', 'comment_deleted', { id: commentId, isAdmin });
  return jsonResponse({ ok: true, deleted: commentId });
}

async function handleCreateReport(
  request: Request,
  env: WorkerEnv,
  ctx: ExecutionContext,
): Promise<Response> {
  const body = await readJsonBody(request);
  if (!body) {
    return errorResponse('Invalid JSON payload', 400);
  }

  const clientIp = getClientIp(request);
  const ipHash = await hashIp(clientIp, env);

  if (await isIpBanned(env.DB, ipHash)) {
    return errorResponse('IP address is banned', 403, { code: 'IP_BANNED' });
  }

  const turnstile = await verifyTurnstile({
    token: extractTurnstileToken(body),
    ip: clientIp,
    expectedAction: 'report_item',
    env,
  });
  if (!turnstile.ok) {
    return errorResponse(turnstile.error || 'Turnstile verification failed', 403, {
      code: 'TURNSTILE_FAILED',
    });
  }

  const rl = await checkRateLimit(env.DB, ipHash, 'report_item');
  if (!rl.allowed) {
    return jsonResponse(
      { ok: false, error: 'Report rate limit exceeded (max 10 per hour)', code: 'RATE_LIMITED' },
      429,
      { 'Retry-After': String(rl.retryAfterSeconds) },
    );
  }

  const itemType = cleanString(body.item_type, 32);
  const itemId = cleanString(body.item_id, 120);
  const reason = cleanString(body.reason, 80);
  const detail = cleanString(body.detail, 1000);

  if (!VALID_REPORT_TYPES.has(itemType) || !itemId || !reason) {
    return errorResponse('Invalid or missing report fields (item_type, item_id, reason)', 400);
  }

  const id = `rpt-${randomTokenHex(8)}`;
  const createdAt = new Date().toISOString();

  await env.DB
    .prepare(
      `INSERT INTO reports (id, item_type, item_id, reason, detail, ip_hash, status, reviewed, created_at)
       VALUES (?, ?, ?, ?, ?, ?, 'open', 0, ?)`,
    )
    .bind(id, itemType, itemId, reason, detail, ipHash, createdAt)
    .run();

  await recordRateLimit(env.DB, ipHash, 'report_item');

  notifyWebhook(env, ctx, {
    type: 'new_report',
    id,
    summary: `Report on ${itemType}:${itemId} (${reason})`,
    meta: { itemType, itemId, reason },
  });

  logJson('info', 'report_created', { id, itemType, itemId, ipHash });

  return jsonResponse(
    {
      ok: true,
      report: {
        id,
        item_type: itemType,
        item_id: itemId,
        reason,
        detail,
        status: 'open',
        created_at: createdAt,
      },
    },
    201,
  );
}

async function handleSyncCreate(request: Request, env: WorkerEnv): Promise<Response> {
  const body = (await readJsonBody(request)) || {};
  const payload = normalizeSyncPayload(body.payload ?? body);
  const updatedAt =
    typeof body.updatedAt === 'number' && Number.isFinite(body.updatedAt)
      ? body.updatedAt
      : Date.now();

  let syncKey = randomSyncKey();
  for (let attempt = 0; attempt < 5; attempt += 1) {
    const exists = await env.DB
      .prepare('SELECT sync_key FROM sync_profiles WHERE sync_key = ? LIMIT 1')
      .bind(syncKey)
      .first();
    if (!exists) break;
    syncKey = randomSyncKey();
  }

  const createdAt = new Date().toISOString();
  await env.DB
    .prepare(
      `INSERT INTO sync_profiles (sync_key, payload_json, updated_at, created_at)
       VALUES (?, ?, ?, ?)`,
    )
    .bind(syncKey, JSON.stringify(payload), updatedAt, createdAt)
    .run();

  return jsonResponse({ ok: true, syncKey, payload, updatedAt }, 201);
}

async function handleSyncGet(env: WorkerEnv, rawKey: string): Promise<Response> {
  const syncKey = rawKey.trim().toUpperCase();
  if (!isValidSyncKey(syncKey)) {
    return errorResponse('Invalid Sync Key format', 400);
  }

  const row = await env.DB
    .prepare('SELECT sync_key, payload_json, updated_at FROM sync_profiles WHERE sync_key = ? LIMIT 1')
    .bind(syncKey)
    .first<{ sync_key: string; payload_json: string; updated_at: number }>();

  if (!row) {
    return errorResponse('Sync Key not found', 404);
  }

  let payload: SyncStoreShape;
  try {
    payload = normalizeSyncPayload(JSON.parse(row.payload_json));
  } catch {
    payload = normalizeSyncPayload({});
  }

  return jsonResponse({
    ok: true,
    syncKey: row.sync_key,
    payload,
    updatedAt: Number(row.updated_at),
  });
}

async function handleSyncPut(
  request: Request,
  env: WorkerEnv,
  rawKey: string,
): Promise<Response> {
  const syncKey = rawKey.trim().toUpperCase();
  if (!isValidSyncKey(syncKey)) {
    return errorResponse('Invalid Sync Key format', 400);
  }

  const body = await readJsonBody(request);
  if (!body || !body.payload || typeof body.payload !== 'object' || Array.isArray(body.payload)) {
    return errorResponse('Missing payload object', 400);
  }

  const existing = await env.DB
    .prepare('SELECT sync_key, payload_json, updated_at FROM sync_profiles WHERE sync_key = ? LIMIT 1')
    .bind(syncKey)
    .first<{ sync_key: string; payload_json: string; updated_at: number }>();

  if (!existing) {
    return errorResponse('Sync Key not found', 404);
  }

  const incomingUpdatedAt =
    typeof body.updatedAt === 'number' && Number.isFinite(body.updatedAt)
      ? body.updatedAt
      : typeof body.updated_at === 'number' && Number.isFinite(body.updated_at)
        ? body.updated_at
        : Date.now();

  let existingPayload: unknown = {};
  try {
    existingPayload = JSON.parse(existing.payload_json);
  } catch {
    existingPayload = {};
  }

  const merged = mergeSyncPayloads(
    existingPayload,
    Number(existing.updated_at),
    body.payload,
    incomingUpdatedAt,
  );

  await env.DB
    .prepare('UPDATE sync_profiles SET payload_json = ?, updated_at = ? WHERE sync_key = ?')
    .bind(JSON.stringify(merged.payload), merged.updatedAt, syncKey)
    .run();

  return jsonResponse({
    ok: true,
    syncKey,
    payload: merged.payload,
    updatedAt: merged.updatedAt,
  });
}

async function handleAdminFeed(request: Request, env: WorkerEnv): Promise<Response> {
  const url = new URL(request.url);
  const tab = cleanString(url.searchParams.get('tab'), 32) || 'all';

  const [quota, passcodeEnabled, coursesRes, uploadsRes, commentsRes, reportsRes, bannedRes] =
    await Promise.all([
      getQuotaStatus(env.DB, env),
      isPasscodeEnabled(env.DB),
      env.DB.prepare('SELECT * FROM dynamic_courses ORDER BY created_at DESC LIMIT 100').all(),
      env.DB.prepare('SELECT * FROM uploads ORDER BY created_at DESC LIMIT 100').all(),
      env.DB
        .prepare(
          'SELECT id, target_key, parent_id, quote_author, author, body, ip_hash, reviewed, created_at FROM comments ORDER BY created_at DESC LIMIT 100',
        )
        .all(),
      env.DB.prepare('SELECT * FROM reports ORDER BY created_at DESC LIMIT 100').all(),
      env.DB.prepare('SELECT * FROM banned_ips ORDER BY created_at DESC LIMIT 100').all(),
    ]);

  const courses = (coursesRes.results || []) as Array<Record<string, unknown>>;
  const uploads = ((uploadsRes.results || []) as Array<Record<string, unknown>>).map((u) => {
    let files: StoredFileMeta[] = [];
    try {
      files = JSON.parse(String(u.files_json || '[]')) as StoredFileMeta[];
    } catch {
      files = [];
    }
    return { ...u, files };
  });
  const comments = (commentsRes.results || []) as Array<Record<string, unknown>>;
  const reports = (reportsRes.results || []) as Array<Record<string, unknown>>;
  const bannedIps = (bannedRes.results || []) as Array<Record<string, unknown>>;

  const tagRows = (
    rows: Array<Record<string, unknown>>,
    itemType: string,
  ): Array<Record<string, unknown>> => rows.map((row) => ({ ...row, item_type: itemType }));

  const allItems: Array<Record<string, unknown>> = [
    ...tagRows(courses, 'course'),
    ...tagRows(uploads, 'upload'),
    ...tagRows(comments, 'comment'),
    ...tagRows(reports, 'report'),
  ].sort((a, b) => String(b.created_at ?? '').localeCompare(String(a.created_at ?? '')));

  const unreviewed = allItems.filter((item) => Number(item.reviewed ?? 0) === 0);

  let items: Array<Record<string, unknown>> = allItems;
  if (tab === 'unreviewed') items = unreviewed;
  else if (tab === 'courses') items = tagRows(courses, 'course');
  else if (tab === 'uploads') items = tagRows(uploads, 'upload');
  else if (tab === 'comments') items = tagRows(comments, 'comment');
  else if (tab === 'reports') items = tagRows(reports, 'report');

  return jsonResponse({
    ok: true,
    quota,
    passcodeEnabled,
    counts: {
      unreviewed: unreviewed.length,
      courses: courses.length,
      uploads: uploads.length,
      comments: comments.length,
      reports: reports.length,
    },
    items,
    courses,
    uploads,
    comments,
    reports,
    bannedIps,
  });
}

async function handleAdminReview(request: Request, env: WorkerEnv): Promise<Response> {
  const body = await readJsonBody(request);
  if (!body) {
    return errorResponse('Invalid JSON payload', 400);
  }

  const itemType = cleanString(body.item_type, 32);
  const id = cleanString(body.id, 120);
  const reviewed = body.reviewed === false ? 0 : 1;

  if (!VALID_ADMIN_ITEM_TYPES.has(itemType) || !id) {
    return errorResponse('Invalid item_type or id', 400);
  }

  if (itemType === 'course') {
    await env.DB.prepare('UPDATE dynamic_courses SET reviewed = ? WHERE id = ?').bind(reviewed, id).run();
  } else if (itemType === 'chapter') {
    await env.DB.prepare('UPDATE dynamic_chapters SET reviewed = ? WHERE id = ?').bind(reviewed, id).run();
  } else if (itemType === 'upload') {
    await env.DB.prepare('UPDATE uploads SET reviewed = ? WHERE id = ?').bind(reviewed, id).run();
  } else if (itemType === 'comment') {
    await env.DB.prepare('UPDATE comments SET reviewed = ? WHERE id = ?').bind(reviewed, id).run();
  } else if (itemType === 'report') {
    const status = cleanString(body.status, 32) || (reviewed ? 'resolved' : 'open');
    await env.DB
      .prepare('UPDATE reports SET reviewed = ?, status = ? WHERE id = ?')
      .bind(reviewed, status, id)
      .run();
  }

  logJson('info', 'admin_reviewed', { itemType, id, reviewed });
  return jsonResponse({ ok: true, item_type: itemType, id, reviewed: Boolean(reviewed) });
}

async function deleteUploadRowAndObjects(env: WorkerEnv, uploadId: string): Promise<boolean> {
  const row = await env.DB
    .prepare('SELECT id, files_json, total_bytes FROM uploads WHERE id = ? LIMIT 1')
    .bind(uploadId)
    .first<{ id: string; files_json: string; total_bytes: number }>();

  if (!row) {
    return false;
  }

  let keys: string[] = [];
  try {
    const files = JSON.parse(row.files_json || '[]') as Array<{ key?: string }>;
    keys = files.map((f) => f.key).filter((k): k is string => Boolean(k));
  } catch {
    keys = [];
  }

  await deleteR2KeysAndDecrementQuota(env.DB, env.BUCKET, keys, Number(row.total_bytes || 0));
  await env.DB.prepare('DELETE FROM uploads WHERE id = ?').bind(uploadId).run();
  return true;
}

async function handleAdminDeleteItem(request: Request, env: WorkerEnv): Promise<Response> {
  const url = new URL(request.url);
  const body = (await readJsonBody(request)) || {};
  const itemType = cleanString(body.item_type ?? url.searchParams.get('item_type'), 32);
  const id = cleanString(body.id ?? url.searchParams.get('id'), 120);

  if (!VALID_ADMIN_ITEM_TYPES.has(itemType) || !id) {
    return errorResponse('Invalid item_type or id', 400);
  }

  if (itemType === 'upload') {
    const deleted = await deleteUploadRowAndObjects(env, id);
    if (!deleted) {
      return errorResponse('Upload not found', 404);
    }
  } else if (itemType === 'course') {
    const courseUploads = await env.DB
      .prepare('SELECT id FROM uploads WHERE course_id = ?')
      .bind(id)
      .all<{ id: string }>();
    for (const u of courseUploads.results || []) {
      await deleteUploadRowAndObjects(env, u.id);
    }
    await env.DB.prepare('DELETE FROM dynamic_chapters WHERE course_id = ?').bind(id).run();
    await env.DB.prepare('DELETE FROM dynamic_courses WHERE id = ?').bind(id).run();
  } else if (itemType === 'chapter') {
    await env.DB.prepare('DELETE FROM dynamic_chapters WHERE id = ?').bind(id).run();
  } else if (itemType === 'comment') {
    await env.DB.prepare('DELETE FROM comments WHERE id = ?').bind(id).run();
  } else if (itemType === 'report') {
    await env.DB.prepare('DELETE FROM reports WHERE id = ?').bind(id).run();
  }

  logJson('info', 'admin_deleted_item', { itemType, id });
  return jsonResponse({ ok: true, deleted: { item_type: itemType, id } });
}

async function handleAdminBan(
  request: Request,
  env: WorkerEnv,
  method: 'POST' | 'DELETE',
): Promise<Response> {
  const url = new URL(request.url);
  const body = (await readJsonBody(request)) || {};
  const ipHash = cleanString(body.ip_hash ?? url.searchParams.get('ip_hash'), 128);

  if (!ipHash) {
    return errorResponse('Missing ip_hash', 400);
  }

  if (method === 'POST') {
    const reason = cleanString(body.reason, 200);
    const createdAt = new Date().toISOString();
    await env.DB
      .prepare(
        `INSERT INTO banned_ips (ip_hash, reason, created_at)
         VALUES (?, ?, ?)
         ON CONFLICT(ip_hash) DO UPDATE SET reason = excluded.reason`,
      )
      .bind(ipHash, reason, createdAt)
      .run();
    logJson('info', 'admin_banned_ip', { ipHash });
    return jsonResponse({ ok: true, ip_hash: ipHash, banned: true });
  }

  await env.DB.prepare('DELETE FROM banned_ips WHERE ip_hash = ?').bind(ipHash).run();
  logJson('info', 'admin_unbanned_ip', { ipHash });
  return jsonResponse({ ok: true, ip_hash: ipHash, banned: false });
}

async function handleAdminSettings(request: Request, env: WorkerEnv): Promise<Response> {
  const body = await readJsonBody(request);
  if (!body) {
    return errorResponse('Invalid JSON payload', 400);
  }

  const rawFlag = body.passcode_enabled ?? body.passcodeEnabled;
  if (rawFlag === undefined) {
    return errorResponse('Missing passcode_enabled setting', 400);
  }

  const enabled = rawFlag === true || rawFlag === '1' || rawFlag === 1;
  const val = enabled ? '1' : '0';
  const updatedAt = new Date().toISOString();

  await env.DB
    .prepare(
      `INSERT INTO site_settings (key, value, updated_at)
       VALUES ('passcode_enabled', ?, ?)
       ON CONFLICT(key) DO UPDATE SET value = excluded.value, updated_at = excluded.updated_at`,
    )
    .bind(val, updatedAt)
    .run();

  logJson('info', 'admin_settings_updated', { passcodeEnabled: enabled });
  return jsonResponse({ ok: true, passcodeEnabled: enabled });
}

async function handleDynamicLlmsTxt(
  request: Request,
  env: WorkerEnv,
  headOnly = false,
): Promise<Response> {
  const origin = new URL(request.url).origin;
  const headers: Record<string, string> = {
    'Content-Type': 'text/plain; charset=utf-8',
    'Cache-Control': 'public, max-age=300',
    ...PUBLIC_READ_HEADERS,
  };

  if (headOnly) {
    return new Response(null, { status: 200, headers });
  }

  const [coursesRes, chaptersRes, uploadsRes] = await Promise.all([
    env.DB
      .prepare(
        `SELECT id, code, name_zh, name_en, category, term, school, summary, author, created_at
         FROM dynamic_courses
         ORDER BY created_at DESC
         LIMIT 200`,
      )
      .all<Record<string, unknown>>(),
    env.DB
      .prepare(
        `SELECT id, course_id, chapter, title, tldr, body_md, author, created_at
         FROM dynamic_chapters
         ORDER BY created_at DESC
         LIMIT 200`,
      )
      .all<Record<string, unknown>>(),
    env.DB
      .prepare(
        `SELECT id, course_id, chapter, title, tldr, body_md, author, files_json, created_at
         FROM uploads
         ORDER BY created_at DESC
         LIMIT 200`,
      )
      .all<Record<string, unknown>>(),
  ]);

  const courses = coursesRes.results || [];
  const chapters = chaptersRes.results || [];
  const uploads = uploadsRes.results || [];

  const coursePageUrl = (cid: string): string =>
    cid.startsWith('dyn-')
      ? `${origin}/course.html?id=${encodeURIComponent(cid)}`
      : `${origin}/c/${encodeURIComponent(cid)}/index.html`;

  const lines: string[] = [
    '# LUT / HEBUT 社区共建动态课程与投稿资料索引 (/api/llms.txt)',
    '',
    `> 主站全量静态讲义索引: ${origin}/llms.txt`,
    '> 本页面实时汇总同学新建课程、社区补充章节与上传资料（含公开下载直链）。',
    '',
    `## 同学新建课程 (${courses.length})`,
    '',
  ];

  if (courses.length === 0) {
    lines.push('（暂无动态新建课程）', '');
  } else {
    for (const c of courses) {
      const cid = String(c.id || '');
      lines.push(
        `### ${String(c.code || '')} · ${String(c.name_zh || '')}${c.name_en ? ` (${String(c.name_en)})` : ''}`,
        '',
        `- 课程页面: ${coursePageUrl(cid)}`,
        `- 社区 JSON 接口: ${origin}/api/courses/${encodeURIComponent(cid)}/community`,
        `- 学校/学期: ${String(c.school || 'LUT')} · ${String(c.term || '')}`,
      );
      if (c.summary) lines.push(`- 简介: ${String(c.summary)}`);
      lines.push('');
    }
  }

  if (chapters.length > 0) {
    lines.push(`## 社区补充章节 (${chapters.length})`, '');
    for (const ch of chapters) {
      const cid = String(ch.course_id || '');
      lines.push(
        `### [${cid}] ${String(ch.chapter || '')} · ${String(ch.title || '')}`,
        '',
        `- 所属课程页: ${coursePageUrl(cid)}`,
        `- 投稿者: ${String(ch.author || '匿名同学')} · 时间: ${String(ch.created_at || '')}`,
      );
      if (ch.tldr) lines.push(`- 摘要: ${String(ch.tldr)}`);
      if (ch.body_md) {
        lines.push('', String(ch.body_md).trim(), '');
      } else {
        lines.push('');
      }
    }
  }

  lines.push(`## 同学投稿笔记与附件 (${uploads.length})`, '');
  if (uploads.length === 0) {
    lines.push('（暂无社区投稿笔记或附件）', '');
  } else {
    for (const u of uploads) {
      const cid = String(u.course_id || '');
      let files: StoredFileMeta[] = [];
      try {
        files = JSON.parse(String(u.files_json || '[]')) as StoredFileMeta[];
      } catch {
        files = [];
      }
      lines.push(
        `### [${cid}] ${String(u.chapter || '')} · ${String(u.title || '')}`,
        '',
        `- 所属课程页: ${coursePageUrl(cid)}`,
        `- 投稿者: ${String(u.author || '匿名同学')} · 时间: ${String(u.created_at || '')}`,
      );
      if (u.tldr) lines.push(`- 摘要: ${String(u.tldr)}`);
      if (files.length > 0) {
        lines.push('- 附件下载直链:');
        for (const f of files) {
          const rawUrl = String(f.url || '');
          const fileUrl = rawUrl.startsWith('http') ? rawUrl : `${origin}${rawUrl}`;
          lines.push(
            `  - [${String(f.name || 'file')}](${fileUrl}) (${String(f.contentType || 'application/octet-stream')}, ${Number(f.size || 0)} B)`,
          );
        }
      }
      if (u.body_md) {
        lines.push('', String(u.body_md).trim(), '');
      } else {
        lines.push('');
      }
    }
  }

  return new Response(`${lines.join('\n').trimEnd()}\n`, { status: 200, headers });
}

export async function handleApiRequest(
  request: Request,
  env: WorkerEnv,
  ctx: ExecutionContext,
): Promise<Response> {
  const url = new URL(request.url);
  const path = url.pathname;
  const method = request.method.toUpperCase();

  if ((method === 'GET' || method === 'HEAD') && path === '/api/health') {
    const resp = await handleHealth(env);
    return method === 'HEAD' ? asHeadResponse(resp) : resp;
  }

  if (path === '/api/llms.txt') {
    if (method === 'GET' || method === 'HEAD') {
      return handleDynamicLlmsTxt(request, env, method === 'HEAD');
    }
    return errorResponse('Method not allowed', 405);
  }

  if (path === '/api/courses') {
    if (method === 'GET' || method === 'HEAD') {
      const resp = await handleGetCourses(env);
      return method === 'HEAD' ? asHeadResponse(resp) : resp;
    }
    if (method === 'POST') return handleCreateCourse(request, env, ctx);
    return errorResponse('Method not allowed', 405);
  }

  const communityMatch = path.match(/^\/api\/courses\/([^/]+)\/community$/);
  if (communityMatch) {
    if (method !== 'GET' && method !== 'HEAD') return errorResponse('Method not allowed', 405);
    const resp = await handleGetCourseCommunity(env, decodeURIComponent(communityMatch[1]));
    return method === 'HEAD' ? asHeadResponse(resp) : resp;
  }

  if (path === '/api/uploads') {
    if (method !== 'POST') return errorResponse('Method not allowed', 405);
    return handleCreateUpload(request, env, ctx);
  }

  if (path.startsWith('/api/files/')) {
    if (method !== 'GET' && method !== 'HEAD') return errorResponse('Method not allowed', 405);
    const resp = await handleGetFile(env, path.slice('/api/files/'.length), method === 'HEAD');
    return method === 'HEAD' ? asHeadResponse(resp) : resp;
  }

  if (path === '/api/comments') {
    if (method === 'GET' || method === 'HEAD') {
      const resp = await handleGetComments(request, env);
      return method === 'HEAD' ? asHeadResponse(resp) : resp;
    }
    if (method === 'POST') return handleCreateComment(request, env);
    return errorResponse('Method not allowed', 405);
  }

  const commentMatch = path.match(/^\/api\/comments\/([^/]+)$/);
  if (commentMatch) {
    if (method !== 'DELETE') return errorResponse('Method not allowed', 405);
    return handleDeleteComment(request, env, decodeURIComponent(commentMatch[1]));
  }

  if (path === '/api/reports') {
    if (method !== 'POST') return errorResponse('Method not allowed', 405);
    return handleCreateReport(request, env, ctx);
  }

  if (path === '/api/sync/create') {
    if (method !== 'POST') return errorResponse('Method not allowed', 405);
    return handleSyncCreate(request, env);
  }

  const syncMatch = path.match(/^\/api\/sync\/([^/]+)$/);
  if (syncMatch) {
    const syncKey = decodeURIComponent(syncMatch[1]);
    if (method === 'GET') return handleSyncGet(env, syncKey);
    if (method === 'PUT') return handleSyncPut(request, env, syncKey);
    return errorResponse('Method not allowed', 405);
  }

  if (path.startsWith('/api/admin/')) {
    let resp: Response;
    const authed = await verifyAdminToken(request, env);
    if (!authed) {
      resp = errorResponse('Unauthorized admin request', 401);
    } else if (path === '/api/admin/feed' && method === 'GET') {
      resp = await handleAdminFeed(request, env);
    } else if (path === '/api/admin/review' && method === 'POST') {
      resp = await handleAdminReview(request, env);
    } else if (path === '/api/admin/item' && method === 'DELETE') {
      resp = await handleAdminDeleteItem(request, env);
    } else if (path === '/api/admin/ban' && (method === 'POST' || method === 'DELETE')) {
      resp = await handleAdminBan(request, env, method);
    } else if (path === '/api/admin/settings' && method === 'POST') {
      resp = await handleAdminSettings(request, env);
    } else {
      resp = errorResponse('Admin endpoint not found', 404);
    }

    const headers = new Headers(resp.headers);
    for (const [k, v] of Object.entries(ADMIN_HEADERS)) {
      headers.set(k, v);
    }
    return new Response(resp.body, {
      status: resp.status,
      statusText: resp.statusText,
      headers,
    });
  }

  return errorResponse('API endpoint not found', 404);
}

export default {
  async fetch(request: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    const url = new URL(request.url);
    try {
      if (url.pathname.startsWith('/api/')) {
        return await handleApiRequest(request, env, ctx);
      }
      return await env.ASSETS.fetch(request);
    } catch (err) {
      logJson('error', 'unhandled_worker_error', {
        path: url.pathname,
        method: request.method,
        message: err instanceof Error ? err.message : String(err),
      });
      return errorResponse('Internal server error', 500);
    }
  },
} satisfies ExportedHandler<Env>;
