export interface SecretEnv {
  ADMIN_TOKEN?: string;
  TURNSTILE_SECRET_KEY?: string;
  CLASS_PASSCODE?: string;
  IP_HASH_SALT?: string;
  WEBHOOK_URL?: string;
  TURNSTILE_BYPASS_DEV?: string;
}

type WidenedVars = {
  R2_PUBLIC_BASE: string;
  R2_BASELINE_BYTES: string;
  MAX_R2_BYTES: string;
  MAX_DAILY_UPLOAD_BYTES: string;
  MAX_FILE_BYTES: string;
  MAX_TOTAL_UPLOAD_BYTES: string;
  MAX_FILES_PER_UPLOAD: string;
  TURNSTILE_SITE_KEY: string;
  TURNSTILE_HOSTNAMES: string;
};

export type WorkerEnv = Omit<Env, keyof WidenedVars> & WidenedVars & SecretEnv;

export function logJson(
  level: 'info' | 'warn' | 'error',
  event: string,
  fields: Record<string, unknown> = {},
): void {
  const line = JSON.stringify({
    ts: new Date().toISOString(),
    level,
    event,
    ...fields,
  });
  if (level === 'error') {
    console.error(line);
  } else {
    console.log(line);
  }
}

export function jsonResponse(
  data: unknown,
  status = 200,
  extraHeaders: Record<string, string> = {},
): Response {
  return new Response(JSON.stringify(data), {
    status,
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
      'Cache-Control': 'no-store',
      ...extraHeaders,
    },
  });
}

export function errorResponse(
  error: string,
  status: number,
  extra: Record<string, unknown> = {},
): Response {
  return jsonResponse({ ok: false, error, ...extra }, status);
}
