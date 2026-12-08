import { logJson, type WorkerEnv } from './env';
import { extractExtension } from './security';

export const INLINE_EXTENSIONS = new Set<string>([
  '.pdf',
  '.png',
  '.jpg',
  '.jpeg',
  '.webp',
  '.gif',
]);

const MIME_TYPES: Record<string, string> = {
  '.pdf': 'application/pdf',
  '.pptx': 'application/vnd.openxmlformats-officedocument.presentationml.presentation',
  '.ppt': 'application/vnd.ms-powerpoint',
  '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
  '.doc': 'application/msword',
  '.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
  '.xls': 'application/vnd.ms-excel',
  '.csv': 'text/csv; charset=utf-8',
  '.md': 'text/markdown; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.py': 'text/plain; charset=utf-8',
  '.ipynb': 'application/json; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.yaml': 'text/yaml; charset=utf-8',
  '.yml': 'text/yaml; charset=utf-8',
  '.sql': 'text/plain; charset=utf-8',
  '.tex': 'text/plain; charset=utf-8',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
  '.gif': 'image/gif',
  '.mp3': 'audio/mpeg',
  '.m4a': 'audio/mp4',
  '.wav': 'audio/wav',
  '.mp4': 'video/mp4',
  '.zip': 'application/zip',
};

export interface QuotaStatus {
  baselineBytes: number;
  uploadsBytes: number;
  usedBytes: number;
  maxBytes: number;
  dailyUsedBytes: number;
  maxDailyBytes: number;
  uploadsPaused: boolean;
}

export interface StoredFileMeta {
  key: string;
  name: string;
  ext: string;
  size: number;
  contentType: string;
  url: string;
}

export function utcDateKey(nowMs = Date.now()): string {
  return new Date(nowMs).toISOString().slice(0, 10);
}

export function dailySettingKey(nowMs = Date.now()): string {
  return `daily_upload_bytes:${utcDateKey(nowMs)}`;
}

export function sanitizeFilename(rawName: string): string {
  const leaf = rawName.split(/[/\\]/).pop() || 'file';
  const cleaned = leaf
    .replace(/[\u0000-\u001f\u007f"';<>|:*?]/g, '_')
    .replace(/\.\.+/g, '.')
    .trim();
  const safe = cleaned.replace(/^\.+/, '');
  return safe || 'file';
}

export function sanitizeSegment(raw: string): string {
  return raw.replace(/[^a-zA-Z0-9_-]/g, '_').slice(0, 64) || 'misc';
}

export function getMimeType(ext: string): string {
  return MIME_TYPES[ext.toLowerCase()] || 'application/octet-stream';
}

export function buildContentDisposition(filename: string, ext: string): string {
  const lowerExt = ext.toLowerCase();
  const mode = INLINE_EXTENSIONS.has(lowerExt) ? 'inline' : 'attachment';
  const asciiFallback = sanitizeFilename(filename).replace(/[^\x20-\x7e]/g, '_') || 'download';
  const encoded = encodeURIComponent(sanitizeFilename(filename));
  return `${mode}; filename="${asciiFallback}"; filename*=UTF-8''${encoded}`;
}

async function readIntSetting(db: D1Database, key: string, fallback: number): Promise<number> {
  const row = await db
    .prepare('SELECT value FROM site_settings WHERE key = ? LIMIT 1')
    .bind(key)
    .first<{ value: string }>();
  if (!row) {
    return fallback;
  }
  const parsed = Number(row.value);
  return Number.isFinite(parsed) && parsed >= 0 ? parsed : fallback;
}

export async function getQuotaStatus(
  db: D1Database,
  env: WorkerEnv,
  nowMs = Date.now(),
): Promise<QuotaStatus> {
  const envBaseline = Number(env.R2_BASELINE_BYTES);
  const defaultBaseline = Number.isFinite(envBaseline) && envBaseline >= 0 ? envBaseline : 688_905_642;
  const maxBytes = Number(env.MAX_R2_BYTES || 9_126_805_504);
  const maxDailyBytes = Number(env.MAX_DAILY_UPLOAD_BYTES || 524_288_000);

  const [dbBaseline, uploadsBytes, dailyUsedBytes] = await Promise.all([
    readIntSetting(db, 'r2_baseline_bytes', defaultBaseline),
    readIntSetting(db, 'r2_uploads_bytes', 0),
    readIntSetting(db, dailySettingKey(nowMs), 0),
  ]);
  const baselineBytes = env.R2_BASELINE_BYTES ? defaultBaseline : dbBaseline;

  const usedBytes = baselineBytes + uploadsBytes;
  const uploadsPaused = usedBytes >= maxBytes || dailyUsedBytes >= maxDailyBytes;

  return {
    baselineBytes,
    uploadsBytes,
    usedBytes,
    maxBytes,
    dailyUsedBytes,
    maxDailyBytes,
    uploadsPaused,
  };
}

export async function checkUploadQuota(
  db: D1Database,
  env: WorkerEnv,
  incomingBytes: number,
  nowMs = Date.now(),
): Promise<{ ok: boolean; error?: string; code?: string; quota: QuotaStatus }> {
  const quota = await getQuotaStatus(db, env, nowMs);

  if (quota.usedBytes + incomingBytes > quota.maxBytes) {
    return {
      ok: false,
      error: 'Total R2 storage fuse (8.5 GiB) reached; uploads temporarily paused',
      code: 'STORAGE_LIMIT_EXCEEDED',
      quota,
    };
  }

  if (quota.dailyUsedBytes + incomingBytes > quota.maxDailyBytes) {
    return {
      ok: false,
      error: 'Daily UTC upload fuse (500 MiB) reached; please try again tomorrow',
      code: 'DAILY_LIMIT_EXCEEDED',
      quota,
    };
  }

  return { ok: true, quota };
}

export async function rollbackR2Keys(bucket: R2Bucket, keys: string[]): Promise<void> {
  if (keys.length === 0) {
    return;
  }
  try {
    await bucket.delete(keys);
    logJson('warn', 'r2_rollback_completed', { count: keys.length });
  } catch (err) {
    logJson('error', 'r2_rollback_failed', {
      keys,
      message: err instanceof Error ? err.message : String(err),
    });
  }
}

export async function persistUploadWithRollback(options: {
  db: D1Database;
  bucket: R2Bucket;
  uploadId: string;
  courseId: string;
  chapter: string;
  title: string;
  tldr: string;
  bodyMd: string;
  author: string;
  ipHash: string;
  files: File[];
  totalBytes: number;
  nowMs?: number;
}): Promise<{ filesMeta: StoredFileMeta[]; createdAt: string }> {
  const {
    db,
    bucket,
    uploadId,
    courseId,
    chapter,
    title,
    tldr,
    bodyMd,
    author,
    ipHash,
    files,
    totalBytes,
    nowMs = Date.now(),
  } = options;

  const createdAt = new Date(nowMs).toISOString();
  const safeCourse = sanitizeSegment(courseId);
  const uploadedKeys: string[] = [];
  const filesMeta: StoredFileMeta[] = [];

  try {
    for (let idx = 0; idx < files.length; idx += 1) {
      const file = files[idx];
      const safeName = sanitizeFilename(file.name);
      const ext = extractExtension(safeName);
      const contentType = getMimeType(ext);
      const contentDisposition = buildContentDisposition(safeName, ext);
      const key = `uploads/${safeCourse}/${uploadId}/${idx + 1}-${safeName}`;
      const body = await file.arrayBuffer();

      await bucket.put(key, body, {
        httpMetadata: {
          contentType,
          contentDisposition,
        },
        customMetadata: {
          courseId,
          uploadId,
          originalName: safeName,
        },
      });
      uploadedKeys.push(key);
      filesMeta.push({
        key,
        name: safeName,
        ext,
        size: file.size,
        contentType,
        url: `/api/files/${key.split('/').map(encodeURIComponent).join('/')}`,
      });
    }
  } catch (err) {
    await rollbackR2Keys(bucket, uploadedKeys);
    throw err;
  }

  const dailyKey = dailySettingKey(nowMs);
  try {
    await db
      .prepare(
        `INSERT INTO uploads
         (id, course_id, chapter, title, tldr, body_md, author, files_json, total_bytes, ip_hash, reviewed, created_at)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0, ?)`,
      )
      .bind(
        uploadId,
        courseId,
        chapter,
        title,
        tldr,
        bodyMd,
        author,
        JSON.stringify(filesMeta),
        totalBytes,
        ipHash,
        createdAt,
      )
      .run();

    await db
      .prepare(
        `INSERT INTO site_settings (key, value, updated_at)
         VALUES ('r2_uploads_bytes', CAST(? AS TEXT), ?)
         ON CONFLICT(key) DO UPDATE SET
           value = CAST(MAX(0, CAST(site_settings.value AS INTEGER) + ?) AS TEXT),
           updated_at = excluded.updated_at`,
      )
      .bind(totalBytes, createdAt, totalBytes)
      .run();

    await db
      .prepare(
        `INSERT INTO site_settings (key, value, updated_at)
         VALUES (?, CAST(? AS TEXT), ?)
         ON CONFLICT(key) DO UPDATE SET
           value = CAST(MAX(0, CAST(site_settings.value AS INTEGER) + ?) AS TEXT),
           updated_at = excluded.updated_at`,
      )
      .bind(dailyKey, totalBytes, createdAt, totalBytes)
      .run();
  } catch (err) {
    await rollbackR2Keys(bucket, uploadedKeys);
    throw err;
  }

  return { filesMeta, createdAt };
}

export async function deleteR2KeysAndDecrementQuota(
  db: D1Database,
  bucket: R2Bucket,
  keys: string[],
  bytesToDecrement: number,
  nowMs = Date.now(),
): Promise<void> {
  if (keys.length > 0) {
    await bucket.delete(keys);
  }
  if (bytesToDecrement > 0) {
    const updatedAt = new Date(nowMs).toISOString();
    await db
      .prepare(
        `INSERT INTO site_settings (key, value, updated_at)
         VALUES ('r2_uploads_bytes', '0', ?)
         ON CONFLICT(key) DO UPDATE SET
           value = CAST(MAX(0, CAST(site_settings.value AS INTEGER) - ?) AS TEXT),
           updated_at = excluded.updated_at`,
      )
      .bind(updatedAt, bytesToDecrement)
      .run();
  }
}
