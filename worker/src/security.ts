import { logJson, type WorkerEnv } from './env';

export type RateLimitAction =
  | 'create_course'
  | 'upload_note'
  | 'post_comment'
  | 'report_item';

export interface RateLimitRule {
  limit: number;
  windowMs: number;
}

export const RATE_LIMIT_RULES: Record<RateLimitAction, RateLimitRule> = {
  create_course: { limit: 2, windowMs: 24 * 60 * 60 * 1000 },
  upload_note: { limit: 5, windowMs: 60 * 60 * 1000 },
  post_comment: { limit: 20, windowMs: 60 * 60 * 1000 },
  report_item: { limit: 10, windowMs: 60 * 60 * 1000 },
};

export const ALLOWED_ATTACHMENT_EXTENSIONS = new Set<string>([
  '.pdf',
  '.pptx',
  '.ppt',
  '.docx',
  '.doc',
  '.xlsx',
  '.xls',
  '.csv',
  '.md',
  '.txt',
  '.py',
  '.ipynb',
  '.json',
  '.yaml',
  '.yml',
  '.sql',
  '.tex',
  '.png',
  '.jpg',
  '.jpeg',
  '.webp',
  '.gif',
  '.mp3',
  '.m4a',
  '.wav',
  '.mp4',
  '.zip',
]);

export const BLOCKED_ATTACHMENT_EXTENSIONS = new Set<string>([
  '.html',
  '.htm',
  '.xhtml',
  '.svg',
  '.js',
  '.mjs',
  '.cjs',
  '.exe',
  '.dll',
  '.bat',
  '.cmd',
  '.ps1',
  '.sh',
  '.jar',
  '.php',
  '.aspx',
  '.jsp',
  '.msi',
  '.scr',
  '.com',
]);

const SYNC_KEY_ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
const SYNC_KEY_REGEX = /^LUT-[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{4}$/;
const TURNSTILE_VERIFY_URL = 'https://challenges.cloudflare.com/turnstile/v0/siteverify';

const encoder = new TextEncoder();

export async function sha256Bytes(input: string): Promise<Uint8Array> {
  const digest = await crypto.subtle.digest('SHA-256', encoder.encode(input));
  return new Uint8Array(digest);
}

export async function sha256Hex(input: string): Promise<string> {
  const bytes = await sha256Bytes(input);
  let out = '';
  for (let i = 0; i < bytes.length; i += 1) {
    out += bytes[i].toString(16).padStart(2, '0');
  }
  return out;
}

export async function timingSafeEqual(a: string, b: string): Promise<boolean> {
  const [digestA, digestB] = await Promise.all([sha256Bytes(a), sha256Bytes(b)]);
  const subtle = crypto.subtle as SubtleCrypto & {
    timingSafeEqual?: (left: BufferSource, right: BufferSource) => boolean;
  };
  if (typeof subtle.timingSafeEqual === 'function') {
    return subtle.timingSafeEqual(digestA, digestB);
  }
  let diff = 0;
  for (let i = 0; i < digestA.length; i += 1) {
    diff |= digestA[i] ^ digestB[i];
  }
  return diff === 0;
}

export function randomTokenHex(byteLength = 24): string {
  const buf = new Uint8Array(byteLength);
  crypto.getRandomValues(buf);
  let out = '';
  for (let i = 0; i < buf.length; i += 1) {
    out += buf[i].toString(16).padStart(2, '0');
  }
  return out;
}

export function randomSyncKey(): string {
  const buf = new Uint8Array(12);
  crypto.getRandomValues(buf);
  const chars: string[] = [];
  for (let i = 0; i < buf.length; i += 1) {
    chars.push(SYNC_KEY_ALPHABET[buf[i] % SYNC_KEY_ALPHABET.length]);
  }
  return `LUT-${chars.slice(0, 4).join('')}-${chars.slice(4, 8).join('')}-${chars.slice(8, 12).join('')}`;
}

export function isValidSyncKey(key: string): boolean {
  return SYNC_KEY_REGEX.test(key);
}

export function getClientIp(request: Request): string {
  const cfIp = request.headers.get('CF-Connecting-IP');
  if (cfIp && cfIp.trim()) {
    return cfIp.trim();
  }
  const forwarded = request.headers.get('X-Forwarded-For');
  if (forwarded && forwarded.trim()) {
    return forwarded.split(',')[0].trim();
  }
  return '127.0.0.1';
}

export async function hashIp(ip: string, env: WorkerEnv): Promise<string> {
  const salt = env.IP_HASH_SALT || 'lut-study-site-default-salt';
  return sha256Hex(`${salt}:${ip}`);
}

export async function verifyAdminToken(request: Request, env: WorkerEnv): Promise<boolean> {
  const expected = env.ADMIN_TOKEN;
  if (!expected) {
    return false;
  }
  const auth = request.headers.get('Authorization') || '';
  if (!auth.startsWith('Bearer ')) {
    return false;
  }
  const token = auth.slice('Bearer '.length).trim();
  if (!token) {
    return false;
  }
  return timingSafeEqual(token, expected);
}

export async function isPasscodeEnabled(db: D1Database): Promise<boolean> {
  const row = await db
    .prepare("SELECT value FROM site_settings WHERE key = 'passcode_enabled' LIMIT 1")
    .first<{ value: string }>();
  return row?.value === '1';
}

export async function verifyPasscode(
  provided: string | null | undefined,
  env: WorkerEnv,
): Promise<boolean> {
  const expected = env.CLASS_PASSCODE;
  if (!expected || !provided) {
    return false;
  }
  return timingSafeEqual(provided, expected);
}

export interface TurnstileCheckResult {
  ok: boolean;
  bypassed?: boolean;
  error?: string;
}

export async function verifyTurnstile(options: {
  token: string | null | undefined;
  ip: string;
  expectedAction: string;
  env: WorkerEnv;
  fetchFn?: typeof fetch;
}): Promise<TurnstileCheckResult> {
  const { token, ip, expectedAction, env, fetchFn = fetch } = options;

  if (env.TURNSTILE_BYPASS_DEV === '1') {
    return { ok: true, bypassed: true };
  }

  if (!env.TURNSTILE_SECRET_KEY) {
    logJson('warn', 'turnstile_missing_secret', { expectedAction });
    return { ok: false, error: 'Turnstile verification is not configured' };
  }

  const trimmedToken = typeof token === 'string' ? token.trim() : '';
  if (!trimmedToken) {
    return { ok: false, error: 'Missing Turnstile verification token' };
  }

  const expectedHostnames = new Set(
    (env.TURNSTILE_HOSTNAMES || '')
      .split(',')
      .map((h) => h.trim().toLowerCase())
      .filter(Boolean),
  );

  if (expectedHostnames.size === 0) {
    logJson('warn', 'turnstile_missing_hostnames', { expectedAction });
    return { ok: false, error: 'Turnstile hostnames are not configured' };
  }

  try {
    const formBody = new URLSearchParams({
      secret: env.TURNSTILE_SECRET_KEY,
      response: trimmedToken,
      remoteip: ip,
    });

    const resp = await fetchFn(TURNSTILE_VERIFY_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: formBody.toString(),
      signal: AbortSignal.timeout(10_000),
    });

    if (!resp.ok) {
      logJson('warn', 'turnstile_http_error', { status: resp.status, expectedAction });
      return { ok: false, error: 'Turnstile verification failed' };
    }

    const data = (await resp.json()) as {
      success?: boolean;
      action?: string;
      hostname?: string;
      'error-codes'?: string[];
    };

    if (data.success !== true) {
      logJson('warn', 'turnstile_rejected', {
        expectedAction,
        errorCodes: data['error-codes'] ?? [],
      });
      return { ok: false, error: 'Turnstile verification rejected' };
    }

    if (data.action !== expectedAction) {
      logJson('warn', 'turnstile_action_mismatch', {
        expectedAction,
        actualAction: data.action ?? null,
      });
      return { ok: false, error: 'Turnstile action mismatch' };
    }

    const hostname = typeof data.hostname === 'string' ? data.hostname.toLowerCase() : '';
    if (!expectedHostnames.has(hostname)) {
      logJson('warn', 'turnstile_hostname_mismatch', {
        expectedAction,
        hostname,
      });
      return { ok: false, error: 'Turnstile hostname mismatch' };
    }

    return { ok: true };
  } catch (err) {
    logJson('error', 'turnstile_exception', {
      expectedAction,
      message: err instanceof Error ? err.message : String(err),
    });
    return { ok: false, error: 'Turnstile verification error' };
  }
}

export async function isIpBanned(db: D1Database, ipHash: string): Promise<boolean> {
  const row = await db
    .prepare('SELECT ip_hash FROM banned_ips WHERE ip_hash = ? LIMIT 1')
    .bind(ipHash)
    .first<{ ip_hash: string }>();
  return Boolean(row);
}

export interface RateLimitStatus {
  allowed: boolean;
  count: number;
  limit: number;
  retryAfterSeconds: number;
}

export async function checkRateLimit(
  db: D1Database,
  ipHash: string,
  action: RateLimitAction,
  nowMs = Date.now(),
): Promise<RateLimitStatus> {
  const rule = RATE_LIMIT_RULES[action];
  const cutoff = nowMs - rule.windowMs;
  const row = await db
    .prepare(
      'SELECT COUNT(*) AS cnt, MIN(created_at) AS oldest FROM rate_limits WHERE ip_hash = ? AND action = ? AND created_at >= ?',
    )
    .bind(ipHash, action, cutoff)
    .first<{ cnt: number; oldest: number | null }>();

  const count = Number(row?.cnt ?? 0);
  if (count >= rule.limit) {
    const oldest = Number(row?.oldest ?? nowMs);
    const retryAfterSeconds = Math.max(1, Math.ceil((oldest + rule.windowMs - nowMs) / 1000));
    return { allowed: false, count, limit: rule.limit, retryAfterSeconds };
  }
  return { allowed: true, count, limit: rule.limit, retryAfterSeconds: 0 };
}

export async function recordRateLimit(
  db: D1Database,
  ipHash: string,
  action: RateLimitAction,
  nowMs = Date.now(),
): Promise<void> {
  await db
    .prepare('INSERT INTO rate_limits (ip_hash, action, created_at) VALUES (?, ?, ?)')
    .bind(ipHash, action, nowMs)
    .run();
}

export function extractExtension(filename: string): string {
  const base = filename.split(/[/\\]/).pop() || '';
  const dot = base.lastIndexOf('.');
  if (dot <= 0) {
    return '';
  }
  return base.slice(dot).toLowerCase();
}

export interface FileValidationResult {
  ok: boolean;
  error?: string;
  totalBytes: number;
  extensions: string[];
}

export function validateUploadFiles(files: File[], env: WorkerEnv): FileValidationResult {
  const maxFiles = Number(env.MAX_FILES_PER_UPLOAD || 10);
  const maxFileBytes = Number(env.MAX_FILE_BYTES || 26_214_400);
  const maxTotalBytes = Number(env.MAX_TOTAL_UPLOAD_BYTES || 104_857_600);

  if (files.length > maxFiles) {
    return {
      ok: false,
      error: `Too many files: maximum ${maxFiles} files per upload`,
      totalBytes: 0,
      extensions: [],
    };
  }

  let totalBytes = 0;
  const extensions: string[] = [];

  for (const file of files) {
    const ext = extractExtension(file.name);
    if (ext && BLOCKED_ATTACHMENT_EXTENSIONS.has(ext)) {
      return {
        ok: false,
        error: `Blocked file extension: ${ext}`,
        totalBytes: 0,
        extensions: [],
      };
    }
    if (!ext || !ALLOWED_ATTACHMENT_EXTENSIONS.has(ext)) {
      return {
        ok: false,
        error: `Unsupported file extension: ${ext || '(none)'}`,
        totalBytes: 0,
        extensions: [],
      };
    }
    if (file.size <= 0) {
      return {
        ok: false,
        error: `Empty file not allowed: ${file.name}`,
        totalBytes: 0,
        extensions: [],
      };
    }
    if (file.size > maxFileBytes) {
      return {
        ok: false,
        error: `File exceeds 25 MiB limit: ${file.name}`,
        totalBytes: 0,
        extensions: [],
      };
    }
    totalBytes += file.size;
    extensions.push(ext);
  }

  if (totalBytes > maxTotalBytes) {
    return {
      ok: false,
      error: 'Total upload size exceeds 100 MiB limit',
      totalBytes: 0,
      extensions: [],
    };
  }

  return { ok: true, totalBytes, extensions };
}
