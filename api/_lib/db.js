// One place for the database. On Vercel the Neon integration sets DATABASE_URL by itself.
import { neon } from '@neondatabase/serverless';

let run = null;                       // (text, params) => Promise<rows>
let ready = null;

export function useClient(fn) { run = fn; ready = null; }   // used by tools/dev-server.mjs

const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS comments (
     id         BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
     page       TEXT NOT NULL,
     name       TEXT NOT NULL,
     body       TEXT NOT NULL,
     status     TEXT NOT NULL DEFAULT 'waiting' CHECK (status IN ('waiting', 'approved', 'hidden')),
     reply      TEXT,
     replied_at TIMESTAMPTZ,
     created_at TIMESTAMPTZ NOT NULL DEFAULT now()
   )`,
  `CREATE INDEX IF NOT EXISTS comments_page ON comments (page, status, created_at)`,
  // who did what recently, for rate limits. "who" is a one-way code that changes every day, not an IP address.
  `CREATE TABLE IF NOT EXISTS comment_hits (who TEXT NOT NULL, kind TEXT NOT NULL, at TIMESTAMPTZ NOT NULL DEFAULT now())`,
  `CREATE INDEX IF NOT EXISTS comment_hits_who ON comment_hits (who, kind, at)`,
];

export async function query(text, params = []) {
  if (!run) {
    const url = process.env.DATABASE_URL || process.env.POSTGRES_URL;
    if (!url) throw new Error('DATABASE_URL is not set');
    const sql = neon(url);
    run = (t, p) => sql.query(t, p);
  }
  // create the tables the first time this server instance is used
  ready ||= (async () => { for (const s of SCHEMA) await run(s, []); })().catch((e) => { ready = null; throw e; });
  await ready;
  return run(text, params);
}
