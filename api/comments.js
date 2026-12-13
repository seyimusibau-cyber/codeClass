// GET  /api/comments?page=js/variables   approved comments for one lesson
// POST /api/comments                     a new comment; it waits for approval
import { readFileSync } from 'node:fs';
import { query } from './_lib/db.js';
import { send, readJson, visitor, tooMany, hit } from './_lib/http.js';

const PAGES = new Set(JSON.parse(readFileSync(new URL('./_lib/pages.json', import.meta.url), 'utf8')));
// remove control characters and invisible direction marks, keep normal line breaks
const clean = (s) => String(s ?? '').replace(/\r\n?/g, '\n').replace(/[\u0000-\u0009\u000B-\u001F\u007F​‪-‮⁦-⁩]/g, ' ');

export default async function handler(req, res) {
  try {
    if (req.method === 'GET') {
      const page = new URL(req.url, 'http://x').searchParams.get('page') || '';
      if (!PAGES.has(page)) return send(res, 404, { error: 'Unknown lesson.' });
      const rows = await query(
        `SELECT id::text, name, body, reply, created_at FROM comments
         WHERE page = $1 AND status = 'approved' ORDER BY created_at LIMIT 200`, [page]);
      return send(res, 200, { comments: rows });
    }
    if (req.method !== 'POST') { res.setHeader('Allow', 'GET, POST'); return send(res, 405, { error: 'Not allowed.' }); }

    const d = await readJson(req);
    if (!d) return send(res, 400, { error: 'Could not read that comment.' });
    if (d.website) return send(res, 201, { ok: true });   // hidden field: only robots fill it in
    const page = String(d.page ?? '');
    const name = clean(d.name).replace(/\s+/g, ' ').trim();
    const body = clean(d.body).replace(/\n{3,}/g, '\n\n').trim();
    if (!PAGES.has(page)) return send(res, 400, { error: 'Unknown lesson.' });
    if (name.length < 2 || name.length > 40) return send(res, 400, { error: 'Your name should be 2 to 40 characters.' });
    if (body.length < 3 || body.length > 1500) return send(res, 400, { error: 'Your comment should be 3 to 1,500 characters.' });
    if ((body.match(/https?:\/\/|www\./gi) || []).length > 2) return send(res, 400, { error: 'Please use no more than 2 links.' });

    const who = visitor(req);
    // a whole class on one school Wi-Fi looks like one visitor, so the limit is generous
    if (await tooMany(who, 'comment', 40, 60)) return send(res, 429, { error: 'That is a lot of comments. Please try again in an hour.' });
    await hit(who, 'comment');
    await query(`INSERT INTO comments (page, name, body) VALUES ($1, $2, $3)`, [page, name, body]);
    return send(res, 201, { ok: true });
  } catch (e) {
    console.error('comments:', e.message);
    return send(res, 503, { error: 'Comments are not available right now. Please try again later.' });
  }
}
