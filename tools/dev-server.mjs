// Local preview with working comments: `npm run dev`, then http://localhost:8000
// Uses a throwaway in-memory Postgres (PGlite), so it never touches the real Neon database.
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join, normalize } from 'node:path';
import { PGlite } from '@electric-sql/pglite';
import { useClient } from '../api/_lib/db.js';
import comments from '../api/comments.js';
import moderate from '../api/moderate.js';

process.env.ADMIN_PASSWORD ||= 'local-test-password';
const pg = new PGlite();
useClient(async (t, p) => (await pg.query(t, p)).rows);
const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.xml': 'text/xml', '.txt': 'text/plain' };
const dist = new URL('../dist', import.meta.url).pathname;
const port = process.env.PORT || 8000;
createServer(async (req, res) => {
  const path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  if (path === '/api/comments') return comments(req, res);
  if (path === '/api/moderate') return moderate(req, res);
  try {
    const f = join(dist, normalize(path.endsWith('/') ? path + 'index.html' : path));
    const body = await readFile(f);
    res.setHeader('Content-Type', (types[extname(f)] || 'application/octet-stream') + '; charset=utf-8'); res.end(body);
  } catch { res.statusCode = 404; res.end('Not found'); }
}).listen(port, '127.0.0.1', () => console.log(`http://localhost:${port}  (comments page: /admin.html, password: ${process.env.ADMIN_PASSWORD})`));
