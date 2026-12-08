import { logJson, type WorkerEnv } from './env';

export interface WebhookEvent {
  type: 'new_course' | 'new_upload' | 'new_report';
  id: string;
  summary: string;
  meta?: Record<string, unknown>;
}

export function notifyWebhook(
  env: WorkerEnv,
  ctx: ExecutionContext,
  event: WebhookEvent,
  fetchFn: typeof fetch = fetch,
): void {
  const url = env.WEBHOOK_URL?.trim();
  if (!url) {
    return;
  }

  const task = (async () => {
    try {
      const resp = await fetchFn(url, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json; charset=utf-8' },
        body: JSON.stringify({
          source: 'lut-study-site',
          ts: new Date().toISOString(),
          ...event,
        }),
        signal: AbortSignal.timeout(5_000),
      });
      if (!resp.ok) {
        logJson('warn', 'webhook_non_2xx', {
          type: event.type,
          id: event.id,
          status: resp.status,
        });
      }
    } catch (err) {
      logJson('error', 'webhook_failed', {
        type: event.type,
        id: event.id,
        message: err instanceof Error ? err.message : String(err),
      });
    }
  })();

  ctx.waitUntil(task);
}
