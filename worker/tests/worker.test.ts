import fs from 'node:fs';
import path from 'node:path';
import { DatabaseSync, type SQLInputValue } from 'node:sqlite';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import worker from '../src/index';
import type { WorkerEnv } from '../src/env';
import {
  BLOCKED_ATTACHMENT_EXTENSIONS,
  randomSyncKey,
  timingSafeEqual,
  verifyTurnstile,
} from '../src/security';

const MIGRATION_SQL = fs.readFileSync(
  path.resolve(process.cwd(), 'migrations', '0001_init.sql'),
  { encoding: 'utf-8' },
);

class MockD1PreparedStatement {
  private readonly db: MockD1Database;
  private readonly sql: string;
  private params: SQLInputValue[] = [];

  constructor(db: MockD1Database, sql: string) {
    this.db = db;
    this.sql = sql;
  }

  bind(...values: unknown[]): D1PreparedStatement {
    this.params = values.map((v) => {
      if (v === undefined) return null;
      if (typeof v === 'boolean') return v ? 1 : 0;
      return v as SQLInputValue;
    });
    return this as unknown as D1PreparedStatement;
  }

  private maybeThrowFault(): void {
    if (this.db.failOnSql && this.db.failOnSql.test(this.sql)) {
      throw new Error(`Injected D1 failure for SQL: ${this.sql}`);
    }
  }

  async first<T = Record<string, unknown>>(colName?: string): Promise<T | null> {
    this.maybeThrowFault();
    const stmt = this.db.sqlite.prepare(this.sql);
    const row = stmt.get(...this.params) as Record<string, unknown> | undefined;
    if (!row) return null;
    if (colName) {
      return (row[colName] as T) ?? null;
    }
    return row as T;
  }

  async run<T = Record<string, unknown>>(): Promise<D1Result<T>> {
    this.maybeThrowFault();
    const stmt = this.db.sqlite.prepare(this.sql);
    const info = stmt.run(...this.params);
    return {
      results: [],
      success: true,
      meta: {
        duration: 0,
        size_after: 0,
        rows_read: 0,
        rows_written: Number(info.changes ?? 0),
        last_row_id: Number(info.lastInsertRowid ?? 0),
        changed_db: Number(info.changes ?? 0) > 0,
        changes: Number(info.changes ?? 0),
      },
    } as D1Result<T>;
  }

  async all<T = Record<string, unknown>>(): Promise<D1Result<T>> {
    this.maybeThrowFault();
    const stmt = this.db.sqlite.prepare(this.sql);
    const rows = stmt.all(...this.params) as T[];
    return {
      results: rows,
      success: true,
      meta: {
        duration: 0,
        size_after: 0,
        rows_read: rows.length,
        rows_written: 0,
        last_row_id: 0,
        changed_db: false,
        changes: 0,
      },
    } as D1Result<T>;
  }

  async raw<T = unknown[]>(): Promise<T[]> {
    this.maybeThrowFault();
    const stmt = this.db.sqlite.prepare(this.sql);
    const rows = stmt.all(...this.params) as Record<string, unknown>[];
    return rows.map((r) => Object.values(r) as unknown as T);
  }
}

class MockD1Database {
  readonly sqlite: DatabaseSync;
  failOnSql: RegExp | null = null;

  constructor(initSql: string) {
    this.sqlite = new DatabaseSync(':memory:');
    this.sqlite.exec(initSql);
  }

  prepare(sql: string): D1PreparedStatement {
    return new MockD1PreparedStatement(this, sql) as unknown as D1PreparedStatement;
  }

  async batch<T = unknown>(statements: D1PreparedStatement[]): Promise<D1Result<T>[]> {
    const out: D1Result<T>[] = [];
    for (const stmt of statements) {
      out.push(await stmt.all<T>());
    }
    return out;
  }

  async exec(sql: string): Promise<D1ExecResult> {
    this.sqlite.exec(sql);
    return { count: 1, duration: 0 };
  }

  async dump(): Promise<ArrayBuffer> {
    return new ArrayBuffer(0);
  }
}

interface StoredR2Entry {
  data: Uint8Array;
  httpMetadata?: R2HTTPMetadata;
  customMetadata?: Record<string, string>;
}

class MockR2Bucket {
  readonly objects = new Map<string, StoredR2Entry>();

  async put(
    key: string,
    value: ReadableStream | ArrayBuffer | ArrayBufferView | string | null,
    options?: R2PutOptions,
  ): Promise<R2Object> {
    let bytes: Uint8Array;
    if (value === null) {
      bytes = new Uint8Array(0);
    } else if (typeof value === 'string') {
      bytes = new TextEncoder().encode(value);
    } else if (value instanceof ArrayBuffer) {
      bytes = new Uint8Array(value.slice(0));
    } else if (ArrayBuffer.isView(value)) {
      bytes = new Uint8Array(value.buffer.slice(value.byteOffset, value.byteOffset + value.byteLength));
    } else {
      const buf = await new Response(value).arrayBuffer();
      bytes = new Uint8Array(buf);
    }

    const httpMetadata =
      options?.httpMetadata && !(options.httpMetadata instanceof Headers)
        ? options.httpMetadata
        : undefined;

    this.objects.set(key, {
      data: bytes,
      httpMetadata,
      customMetadata: options?.customMetadata,
    });

    return {
      key,
      size: bytes.byteLength,
      etag: 'mock-etag',
      httpEtag: '"mock-etag"',
      uploaded: new Date(),
      version: '1',
      checksums: { toJSON: () => ({}) },
      storageClass: 'Standard',
      writeHttpMetadata: () => {},
    } as unknown as R2Object;
  }

  async head(key: string): Promise<R2Object | null> {
    const entry = this.objects.get(key);
    if (!entry) return null;
    return {
      key,
      size: entry.data.byteLength,
      etag: 'mock-etag',
      httpEtag: '"mock-etag"',
      uploaded: new Date(),
      version: '1',
      checksums: { toJSON: () => ({}) },
      storageClass: 'Standard',
      httpMetadata: entry.httpMetadata ?? {},
      customMetadata: entry.customMetadata ?? {},
      writeHttpMetadata: () => {},
    } as unknown as R2Object;
  }

  async get(key: string): Promise<R2ObjectBody | null> {
    const entry = this.objects.get(key);
    if (!entry) return null;
    const copy = entry.data.slice();
    const stream = new ReadableStream<Uint8Array>({
      start(controller) {
        controller.enqueue(copy);
        controller.close();
      },
    });
    return {
      key,
      size: copy.byteLength,
      etag: 'mock-etag',
      httpEtag: '"mock-etag"',
      uploaded: new Date(),
      version: '1',
      checksums: { toJSON: () => ({}) },
      storageClass: 'Standard',
      httpMetadata: entry.httpMetadata ?? {},
      customMetadata: entry.customMetadata ?? {},
      body: stream,
      bodyUsed: false,
      arrayBuffer: async () => copy.buffer.slice(copy.byteOffset, copy.byteOffset + copy.byteLength),
      text: async () => new TextDecoder().decode(copy),
      json: async () => JSON.parse(new TextDecoder().decode(copy)),
      blob: async () => new Blob([copy]),
      bytes: async () => copy,
      writeHttpMetadata: () => {},
    } as unknown as R2ObjectBody;
  }

  async delete(keys: string | string[]): Promise<void> {
    const list = Array.isArray(keys) ? keys : [keys];
    for (const k of list) {
      this.objects.delete(k);
    }
  }
}

class MockExecutionContext {
  readonly tasks: Promise<unknown>[] = [];

  waitUntil(promise: Promise<unknown>): void {
    this.tasks.push(promise);
  }

  passThroughOnException(): void {}

  async flush(): Promise<void> {
    await Promise.all(this.tasks);
  }
}

function createTestHarness(overrides: Partial<WorkerEnv> = {}) {
  const db = new MockD1Database(MIGRATION_SQL);
  const bucket = new MockR2Bucket();
  const assetsFetch = vi.fn(async (req: Request) => {
    return new Response(`ASSET:${new URL(req.url).pathname}`, { status: 200 });
  });

  const env: WorkerEnv = {
    DB: db as unknown as D1Database,
    BUCKET: bucket as unknown as R2Bucket,
    ASSETS: { fetch: assetsFetch } as unknown as Fetcher,
    R2_PUBLIC_BASE: 'https://pub-38a7790f275347929341e0a0a8d5f151.r2.dev',
    R2_BASELINE_BYTES: '706562055',
    MAX_R2_BYTES: '9126805504',
    MAX_DAILY_UPLOAD_BYTES: '524288000',
    MAX_FILE_BYTES: '26214400',
    MAX_TOTAL_UPLOAD_BYTES: '104857600',
    MAX_FILES_PER_UPLOAD: '10',
    TURNSTILE_SITE_KEY: '1x00000000000000000000AA',
    TURNSTILE_HOSTNAMES: 'study.lut.example',
    TURNSTILE_SECRET_KEY: 'secret-key',
    TURNSTILE_BYPASS_DEV: '1',
    ADMIN_TOKEN: 'super-secret-admin-token',
    CLASS_PASSCODE: 'lut-class-2026',
    IP_HASH_SALT: 'test-salt',
    WEBHOOK_URL: '',
    ...overrides,
  };

  async function call(
    urlPath: string,
    init: RequestInit = {},
    ip = '203.0.113.10',
  ): Promise<{ response: Response; ctx: MockExecutionContext }> {
    const headers = new Headers(init.headers);
    if (!headers.has('CF-Connecting-IP')) {
      headers.set('CF-Connecting-IP', ip);
    }
    const req = new Request(`https://study.lut.example${urlPath}`, {
      ...init,
      headers,
    });
    const ctx = new MockExecutionContext();
    const response = await worker.fetch(req, env as unknown as Env, ctx as unknown as ExecutionContext);
    await ctx.flush();
    return { response, ctx };
  }

  return { db, bucket, env, assetsFetch, call };
}

describe('LUT Study Site v2 Worker API', () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  it('delegates non-/api/* requests to env.ASSETS.fetch and serves /api/health', async () => {
    const { call, assetsFetch } = createTestHarness();

    const staticRes = await call('/course.html?id=86');
    expect(staticRes.response.status).toBe(200);
    expect(await staticRes.response.text()).toBe('ASSET:/course.html');
    expect(assetsFetch).toHaveBeenCalledTimes(1);

    const healthRes = await call('/api/health');
    expect(healthRes.response.status).toBe(200);
    const health = (await healthRes.response.json()) as Record<string, unknown>;
    expect(health.ok).toBe(true);
    expect(health.online).toBe(true);
    expect(health.passcodeEnabled).toBe(false);
    expect(health.uploadsPaused).toBe(false);
    expect((health.quota as Record<string, number>).baselineBytes).toBe(706562055);
  });

  it('supports publish-first courses and community feed lookup', async () => {
    const { call } = createTestHarness();

    const createRes = await call('/api/courses', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        code: 'CS301',
        name_zh: '分布式系统',
        name_en: 'Distributed Systems',
        category: 'stem-cs',
        school: 'LUT',
        term: '2026-2027',
        summary: 'Raft, Paxos 与一致性模型',
        author: '张同学',
      }),
    });
    expect(createRes.response.status).toBe(201);
    const created = (await createRes.response.json()) as { ok: boolean; course: { id: string; code: string } };
    expect(created.ok).toBe(true);
    expect(created.course.code).toBe('CS301');

    const listRes = await call('/api/courses');
    const listed = (await listRes.response.json()) as { courses: Array<{ id: string }> };
    expect(listed.courses.some((c) => c.id === created.course.id)).toBe(true);

    const commRes = await call(`/api/courses/${created.course.id}/community`);
    expect(commRes.response.status).toBe(200);
    const comm = (await commRes.response.json()) as { course: { id: string }; uploads: unknown[] };
    expect(comm.course.id).toBe(created.course.id);
    expect(comm.uploads).toEqual([]);
  });

  it('handles multipart file uploads and serves /api/files/* with strict sandbox & disposition headers', async () => {
    const { call, bucket } = createTestHarness();

    const form = new FormData();
    form.set('course_id', '86');
    form.set('chapter', '第 2 章 数制与数据表示');
    form.set('title', 'Week 3 补码速查资料');
    form.set('tldr', '含 PDF 讲义与 Python 验证脚本');
    form.set('body_md', '## 补码速记\n\n正数不变，负数取反加一。');
    form.append('files', new File([new Uint8Array([37, 80, 68, 70])], 'notes.pdf', { type: 'application/pdf' }));
    form.append('files', new File(['print(42)\n'], 'demo.py', { type: 'text/x-python' }));

    const upRes = await call('/api/uploads', { method: 'POST', body: form });
    expect(upRes.response.status).toBe(201);
    const upJson = (await upRes.response.json()) as {
      ok: boolean;
      upload: { id: string; files: Array<{ key: string; url: string }> };
    };
    expect(upJson.ok).toBe(true);
    expect(upJson.upload.files).toHaveLength(2);
    expect(bucket.objects.size).toBe(2);

    const pdfUrl = upJson.upload.files[0].url;
    const pdfRes = await call(pdfUrl);
    expect(pdfRes.response.status).toBe(200);
    expect(pdfRes.response.headers.get('X-Content-Type-Options')).toBe('nosniff');
    expect(pdfRes.response.headers.get('Content-Security-Policy')).toBe('sandbox');
    expect(pdfRes.response.headers.get('Content-Disposition')).toMatch(/^inline;/);
    expect(pdfRes.response.headers.get('Content-Type')).toBe('application/pdf');

    const pyUrl = upJson.upload.files[1].url;
    const pyRes = await call(pyUrl);
    expect(pyRes.response.status).toBe(200);
    expect(pyRes.response.headers.get('X-Content-Type-Options')).toBe('nosniff');
    expect(pyRes.response.headers.get('Content-Security-Policy')).toBe('sandbox');
    expect(pyRes.response.headers.get('Content-Disposition')).toMatch(/^attachment;/);
  });

  it('rejects all 20 dangerous extensions and enforces file count & size limits', async () => {
    const { call, bucket } = createTestHarness();

    for (const ext of BLOCKED_ATTACHMENT_EXTENSIONS) {
      const form = new FormData();
      form.set('course_id', '86');
      form.set('chapter', '第 1 章');
      form.append('files', new File(['bad'], `evil${ext}`, { type: 'application/octet-stream' }));
      const res = await call('/api/uploads', { method: 'POST', body: form });
      expect(res.response.status).toBe(400);
    }
    expect(bucket.objects.size).toBe(0);

    // > 10 files rejected
    const tooManyForm = new FormData();
    tooManyForm.set('course_id', '86');
    tooManyForm.set('chapter', '第 1 章');
    for (let i = 0; i < 11; i += 1) {
      tooManyForm.append('files', new File(['ok'], `note-${i}.txt`, { type: 'text/plain' }));
    }
    const manyRes = await call('/api/uploads', { method: 'POST', body: tooManyForm });
    expect(manyRes.response.status).toBe(400);

    // > 25 MiB single file rejected (simulate via custom MAX_FILE_BYTES=100 for fast test)
    const smallLimit = createTestHarness({ MAX_FILE_BYTES: '100' });
    const bigForm = new FormData();
    bigForm.set('course_id', '86');
    bigForm.set('chapter', '第 1 章');
    bigForm.append('files', new File([new Uint8Array(101)], 'big.pdf', { type: 'application/pdf' }));
    const bigRes = await smallLimit.call('/api/uploads', { method: 'POST', body: bigForm });
    expect(bigRes.response.status).toBe(400);
  });

  it('enforces 8.5 GiB total R2 fuse and 500 MiB daily UTC upload fuse', async () => {
    // 8.5 GiB total fuse
    const nearTotalCap = createTestHarness({
      R2_BASELINE_BYTES: '9126805500',
      MAX_R2_BYTES: '9126805504',
    });
    const form1 = new FormData();
    form1.set('course_id', '86');
    form1.set('chapter', '第 1 章');
    form1.append('files', new File([new Uint8Array(10)], 'over-total.pdf', { type: 'application/pdf' }));
    const r1 = await nearTotalCap.call('/api/uploads', { method: 'POST', body: form1 });
    expect(r1.response.status).toBe(507);
    const j1 = (await r1.response.json()) as { code: string };
    expect(j1.code).toBe('STORAGE_LIMIT_EXCEEDED');

    // 500 MiB daily UTC upload fuse
    const nearDailyCap = createTestHarness({
      MAX_DAILY_UPLOAD_BYTES: '20',
    });
    const okForm = new FormData();
    okForm.set('course_id', '86');
    okForm.set('chapter', '第 1 章');
    okForm.append('files', new File([new Uint8Array(20)], 'ok.pdf', { type: 'application/pdf' }));
    expect((await nearDailyCap.call('/api/uploads', { method: 'POST', body: okForm })).response.status).toBe(201);

    const overDailyForm = new FormData();
    overDailyForm.set('course_id', '86');
    overDailyForm.set('chapter', '第 1 章');
    overDailyForm.append('files', new File([new Uint8Array(1)], 'over-daily.pdf', { type: 'application/pdf' }));
    const r2 = await nearDailyCap.call('/api/uploads', { method: 'POST', body: overDailyForm });
    expect(r2.response.status).toBe(507);
    const j2 = (await r2.response.json()) as { code: string };
    expect(j2.code).toBe('DAILY_LIMIT_EXCEEDED');

    const healthAfter = await (await nearDailyCap.call('/api/health')).response.json() as { uploadsPaused: boolean };
    expect(healthAfter.uploadsPaused).toBe(true);
  });

  it('rolls back R2 objects atomically if D1 fails after R2 put', async () => {
    const { call, db, bucket } = createTestHarness();
    db.failOnSql = /INSERT INTO uploads/i;

    const form = new FormData();
    form.set('course_id', '86');
    form.set('chapter', '第 2 章');
    form.append('files', new File([new Uint8Array(64)], 'rollback.pdf', { type: 'application/pdf' }));
    form.append('files', new File([new Uint8Array(32)], 'rollback2.png', { type: 'image/png' }));

    const res = await call('/api/uploads', { method: 'POST', body: form });
    expect(res.response.status).toBe(500);
    expect(bucket.objects.size).toBe(0);
  });

  it('fails closed on Turnstile when TURNSTILE_BYPASS_DEV != "1" (missing, rejected, wrong action, wrong hostname)', async () => {
    const { env, call } = createTestHarness({ TURNSTILE_BYPASS_DEV: '0' });

    // Missing token -> 403
    const missingRes = await call('/api/comments', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ target_key: '86/w1', body: 'Hello' }),
    });
    expect(missingRes.response.status).toBe(403);

    // Wrong action -> 403
    const wrongAction = await verifyTurnstile({
      token: 'tok',
      ip: '1.1.1.1',
      expectedAction: 'post_comment',
      env,
      fetchFn: async () =>
        new Response(
          JSON.stringify({ success: true, action: 'wrong_action', hostname: 'study.lut.example' }),
          { status: 200 },
        ),
    });
    expect(wrongAction.ok).toBe(false);

    // Wrong hostname -> 403
    const wrongHost = await verifyTurnstile({
      token: 'tok',
      ip: '1.1.1.1',
      expectedAction: 'post_comment',
      env,
      fetchFn: async () =>
        new Response(
          JSON.stringify({ success: true, action: 'post_comment', hostname: 'evil.example' }),
          { status: 200 },
        ),
    });
    expect(wrongHost.ok).toBe(false);

    // success: false -> 403
    const failedVerify = await verifyTurnstile({
      token: 'tok',
      ip: '1.1.1.1',
      expectedAction: 'post_comment',
      env,
      fetchFn: async () =>
        new Response(
          JSON.stringify({ success: false, action: 'post_comment', hostname: 'study.lut.example' }),
          { status: 200 },
        ),
    });
    expect(failedVerify.ok).toBe(false);

    // Valid response -> ok
    vi.stubGlobal(
      'fetch',
      vi.fn(async () =>
        new Response(
          JSON.stringify({ success: true, action: 'post_comment', hostname: 'study.lut.example' }),
          { status: 200 },
        ),
      ),
    );
    const validRes = await call('/api/comments', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        target_key: '86/w1',
        body: 'Valid Turnstile comment',
        'cf-turnstile-response': 'valid-tok',
      }),
    });
    expect(validRes.response.status).toBe(201);
  });

  it('enforces per-action rate limits (create_course 2/24h, upload_note 5/h, post_comment 20/h, report_item 10/h)', async () => {
    const { call } = createTestHarness();

    for (let i = 0; i < 2; i += 1) {
      const r = await call('/api/courses', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code: `C${i}`, name_zh: `课程${i}`, category: 'stem-cs' }),
      });
      expect(r.response.status).toBe(201);
    }
    const r3 = await call('/api/courses', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ code: 'C2', name_zh: '课程2', category: 'stem-cs' }),
    });
    expect(r3.response.status).toBe(429);
    expect(r3.response.headers.get('Retry-After')).toBeTruthy();

    for (let i = 0; i < 5; i += 1) {
      const f = new FormData();
      f.set('course_id', '86');
      f.set('chapter', 'ch1');
      f.set('body_md', `note ${i}`);
      expect((await call('/api/uploads', { method: 'POST', body: f })).response.status).toBe(201);
    }
    const f6 = new FormData();
    f6.set('course_id', '86');
    f6.set('chapter', 'ch1');
    f6.set('body_md', 'note 6');
    expect((await call('/api/uploads', { method: 'POST', body: f6 })).response.status).toBe(429);

    for (let i = 0; i < 20; i += 1) {
      const r = await call('/api/comments', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ target_key: '86/w1', body: `c${i}` }),
      });
      expect(r.response.status).toBe(201);
    }
    const c21 = await call('/api/comments', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ target_key: '86/w1', body: 'c21' }),
    });
    expect(c21.response.status).toBe(429);

    for (let i = 0; i < 10; i += 1) {
      const r = await call('/api/reports', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ item_type: 'comment', item_id: `id-${i}`, reason: 'spam' }),
      });
      expect(r.response.status).toBe(201);
    }
    const rpt11 = await call('/api/reports', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ item_type: 'comment', item_id: 'id-11', reason: 'spam' }),
    });
    expect(rpt11.response.status).toBe(429);
  });

  it('supports comment creation, quote-reply metadata, and author X-Delete-Token self-delete', async () => {
    const { call } = createTestHarness();

    const postRes = await call('/api/comments', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        target_key: '86/w3-signed-numbers-and-float',
        author: '李同学',
        body: '补码范围是 [-2^(n-1), 2^(n-1)-1]。',
        parent_id: 'cmt-parent',
        quote_author: '王同学',
        quote_snippet: '8位补码最小值是多少？',
      }),
    });
    expect(postRes.response.status).toBe(201);
    const created = (await postRes.response.json()) as {
      comment: { id: string };
      deleteToken: string;
    };
    expect(created.deleteToken).toBeTruthy();

    // Wrong delete token -> 403
    const badDel = await call(`/api/comments/${created.comment.id}`, {
      method: 'DELETE',
      headers: { 'X-Delete-Token': 'wrong-token' },
    });
    expect(badDel.response.status).toBe(403);

    // Valid delete token -> 200
    const goodDel = await call(`/api/comments/${created.comment.id}`, {
      method: 'DELETE',
      headers: { 'X-Delete-Token': created.deleteToken },
    });
    expect(goodDel.response.status).toBe(200);

    const listRes = await call('/api/comments?target=86%2Fw3-signed-numbers-and-float');
    const listJson = (await listRes.response.json()) as { comments: unknown[] };
    expect(listJson.comments).toHaveLength(0);
  });

  it('generates valid LUT-XXXX-XXXX-XXXX Sync Keys and performs timestamp conflict merge', async () => {
    const { call } = createTestHarness();
    const sampleKey = randomSyncKey();
    expect(sampleKey).toMatch(/^LUT-[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{4}$/);

    const createRes = await call('/api/sync/create', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        updatedAt: 1000,
        payload: {
          lectures: {
            '86/w1': { status: 'done', updatedAt: 1000 },
            '86/w2': { status: 'done', updatedAt: 3000 },
          },
          practice: {
            '86/w1::q1': { status: 'correct', reps: 2, updatedAt: 3000 },
          },
          lastLecture: { id: '86/w2', updatedAt: 3000 },
        },
      }),
    });
    expect(createRes.response.status).toBe(201);
    const { syncKey } = (await createRes.response.json()) as { syncKey: string };

    // Client pushes older global updatedAt (2000) with a newer w1 (4000) and older w2 (1500)
    const putRes = await call(`/api/sync/${syncKey}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        updatedAt: 2000,
        payload: {
          lectures: {
            '86/w1': { status: 'reviewing', updatedAt: 4000 },
            '86/w2': { status: 'in_progress', updatedAt: 1500 },
          },
          practice: {
            '86/w1::q2': { status: 'wrong', reps: 1, updatedAt: 2000 },
          },
          lastLecture: { id: '86/w1', updatedAt: 2000 },
        },
      }),
    });
    expect(putRes.response.status).toBe(200);
    const merged = (await putRes.response.json()) as {
      updatedAt: number;
      payload: {
        lectures: Record<string, { status: string; updatedAt: number }>;
        practice: Record<string, { status: string }>;
        lastLecture: { id: string };
      };
    };

    expect(merged.updatedAt).toBe(4000);
    expect(merged.payload.lectures['86/w1'].status).toBe('reviewing');
    expect(merged.payload.lectures['86/w2'].status).toBe('done');
    expect(merged.payload.practice['86/w1::q1'].status).toBe('correct');
    expect(merged.payload.practice['86/w1::q2'].status).toBe('wrong');
    expect(merged.payload.lastLecture.id).toBe('86/w2');

    const getRes = await call(`/api/sync/${syncKey}`);
    expect(getRes.response.status).toBe(200);
  });

  it('enforces admin auth, passcode toggle, IP ban/unban, and hard delete removing R2 objects', async () => {
    const { call, bucket } = createTestHarness();
    const authHeaders = { Authorization: 'Bearer super-secret-admin-token' };

    // Unauthorized -> 401
    expect((await call('/api/admin/feed')).response.status).toBe(401);

    // Upload a file
    const form = new FormData();
    form.set('course_id', '86');
    form.set('chapter', '第 3 章');
    form.append('files', new File([new Uint8Array(128)], 'slide.pdf', { type: 'application/pdf' }));
    const upRes = await call('/api/uploads', { method: 'POST', body: form });
    const upJson = (await upRes.response.json()) as { upload: { id: string; files: Array<{ url: string }> } };
    expect(bucket.objects.size).toBe(1);

    // Admin feed shows item + quota
    const feedRes = await call('/api/admin/feed?tab=unreviewed', { headers: authHeaders });
    expect(feedRes.response.status).toBe(200);
    const feed = (await feedRes.response.json()) as {
      counts: { unreviewed: number };
      quota: { uploadsBytes: number };
      uploads: Array<{ id: string; ip_hash: string }>;
    };
    expect(feed.counts.unreviewed).toBe(1);
    expect(feed.quota.uploadsBytes).toBe(128);

    // Review item
    const reviewRes = await call('/api/admin/review', {
      method: 'POST',
      headers: { ...authHeaders, 'Content-Type': 'application/json' },
      body: JSON.stringify({ item_type: 'upload', id: upJson.upload.id }),
    });
    expect(reviewRes.response.status).toBe(200);

    // Toggle passcode on -> posting without passcode returns 403 PASSCODE_REQUIRED
    const toggleRes = await call('/api/admin/settings', {
      method: 'POST',
      headers: { ...authHeaders, 'Content-Type': 'application/json' },
      body: JSON.stringify({ passcode_enabled: true }),
    });
    expect(toggleRes.response.status).toBe(200);

    const noPass = await call('/api/comments', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ target_key: '86/w1', body: 'Need passcode' }),
    });
    expect(noPass.response.status).toBe(403);

    const withPass = await call('/api/comments', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        target_key: '86/w1',
        body: 'With valid passcode',
        passcode: 'lut-class-2026',
      }),
    });
    expect(withPass.response.status).toBe(201);

    // Ban & unban IP hash
    const uploaderIpHash = feed.uploads[0].ip_hash;
    expect(
      (
        await call('/api/admin/ban', {
          method: 'POST',
          headers: { ...authHeaders, 'Content-Type': 'application/json' },
          body: JSON.stringify({ ip_hash: uploaderIpHash, reason: 'spam' }),
        })
      ).response.status,
    ).toBe(200);

    const bannedPost = await call('/api/comments', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        target_key: '86/w1',
        body: 'Should be blocked',
        passcode: 'lut-class-2026',
      }),
    });
    expect(bannedPost.response.status).toBe(403);

    expect(
      (
        await call('/api/admin/ban', {
          method: 'DELETE',
          headers: { ...authHeaders, 'Content-Type': 'application/json' },
          body: JSON.stringify({ ip_hash: uploaderIpHash }),
        })
      ).response.status,
    ).toBe(200);

    // Hard delete upload removes D1 row, deletes R2 object, and decrements r2_uploads_bytes
    const delRes = await call('/api/admin/item', {
      method: 'DELETE',
      headers: { ...authHeaders, 'Content-Type': 'application/json' },
      body: JSON.stringify({ item_type: 'upload', id: upJson.upload.id }),
    });
    expect(delRes.response.status).toBe(200);
    expect(bucket.objects.size).toBe(0);
    expect((await call(upJson.upload.files[0].url)).response.status).toBe(404);

    const healthAfter = (await (await call('/api/health')).response.json()) as {
      quota: { uploadsBytes: number };
    };
    expect(healthAfter.quota.uploadsBytes).toBe(0);
  });

  it('triggers webhook asynchronously and swallows webhook errors without failing requests', async () => {
    const fetchMock = vi.fn(async () => {
      throw new Error('webhook offline');
    });
    vi.stubGlobal('fetch', fetchMock);

    const { call } = createTestHarness({ WEBHOOK_URL: 'https://hooks.example.com/notify' });
    const rptRes = await call('/api/reports', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ item_type: 'comment', item_id: 'cmt-1', reason: 'broken link' }),
    });
    expect(rptRes.response.status).toBe(201);
    expect(fetchMock).toHaveBeenCalledTimes(1);
  });

  it('performs constant-time equality checks cleanly', async () => {
    expect(await timingSafeEqual('abc-123', 'abc-123')).toBe(true);
    expect(await timingSafeEqual('abc-123', 'abc-124')).toBe(false);
    expect(await timingSafeEqual('short', 'much-longer-secret')).toBe(false);
  });

  it('supports HEAD on public read endpoints, /api/files/*, /api/llms.txt, and noindex on admin API', async () => {
    const { call } = createTestHarness();
    const authHeaders = { Authorization: 'Bearer super-secret-admin-token' };

    const courseRes = await call('/api/courses', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        code: 'CS401',
        name_zh: '智能体系统',
        name_en: 'Agentic Systems',
        category: 'stem-cs',
        school: 'LUT',
        term: '2026-2027',
        summary: 'Bot & LLM discovery test course',
        author: '测试同学',
      }),
    });
    expect(courseRes.response.status).toBe(201);
    const createdCourse = (await courseRes.response.json()) as { course: { id: string } };

    const form = new FormData();
    form.set('course_id', createdCourse.course.id);
    form.set('chapter', '第 1 章');
    form.set('title', 'Bot 可读取 PDF 讲义');
    form.set('tldr', '包含公开下载直链');
    form.set('body_md', '## 摘要\n\n允许爬虫与 Gemini 笔记本索引读取。');
    form.append('files', new File([new Uint8Array([37, 80, 68, 70, 45])], 'guide.pdf', { type: 'application/pdf' }));
    const upRes = await call('/api/uploads', { method: 'POST', body: form });
    expect(upRes.response.status).toBe(201);
    const upJson = (await upRes.response.json()) as { upload: { files: Array<{ url: string }> } };
    const pdfUrl = upJson.upload.files[0].url;

    for (const path of [
      '/api/health',
      '/api/courses',
      `/api/courses/${createdCourse.course.id}/community`,
      '/api/comments?target=86%2Fw1',
    ]) {
      const headRes = await call(path, { method: 'HEAD' });
      expect(headRes.response.status).toBe(200);
      expect(await headRes.response.text()).toBe('');
      expect(headRes.response.headers.get('Access-Control-Allow-Origin')).toBe('*');
      expect(headRes.response.headers.get('X-Robots-Tag')).toBe('all');
    }

    const headFileRes = await call(pdfUrl, { method: 'HEAD' });
    expect(headFileRes.response.status).toBe(200);
    expect(await headFileRes.response.text()).toBe('');
    expect(headFileRes.response.headers.get('Content-Type')).toBe('application/pdf');
    expect(headFileRes.response.headers.get('Content-Length')).toBe('5');
    expect(headFileRes.response.headers.get('Accept-Ranges')).toBe('bytes');
    expect(headFileRes.response.headers.get('Content-Disposition')).toMatch(/^inline;/);
    expect(headFileRes.response.headers.get('X-Content-Type-Options')).toBe('nosniff');
    expect(headFileRes.response.headers.get('Content-Security-Policy')).toBe('sandbox');
    expect(headFileRes.response.headers.get('X-Robots-Tag')).toBe('all');
    expect(headFileRes.response.headers.get('Access-Control-Allow-Origin')).toBe('*');

    const llmsGet = await call('/api/llms.txt', { method: 'GET' });
    expect(llmsGet.response.status).toBe(200);
    expect(llmsGet.response.headers.get('Content-Type')).toBe('text/plain; charset=utf-8');
    expect(llmsGet.response.headers.get('X-Robots-Tag')).toBe('all');
    expect(llmsGet.response.headers.get('Access-Control-Allow-Origin')).toBe('*');
    const llmsText = await llmsGet.response.text();
    expect(llmsText).toContain('CS401');
    expect(llmsText).toContain('智能体系统');
    expect(llmsText).toContain('Bot 可读取 PDF 讲义');
    expect(llmsText).toContain(`https://study.lut.example${pdfUrl}`);

    const llmsHead = await call('/api/llms.txt', { method: 'HEAD' });
    expect(llmsHead.response.status).toBe(200);
    expect(await llmsHead.response.text()).toBe('');
    expect(llmsHead.response.headers.get('Content-Type')).toBe('text/plain; charset=utf-8');
    expect(llmsHead.response.headers.get('X-Robots-Tag')).toBe('all');

    const adminFeed = await call('/api/admin/feed', { headers: authHeaders });
    expect(adminFeed.response.status).toBe(200);
    expect(adminFeed.response.headers.get('X-Robots-Tag')).toBe('noindex, nofollow');
  });
});
