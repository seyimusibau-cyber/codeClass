// The teacher's side. Every request needs the ADMIN_PASSWORD set in Vercel.
import { query } from './_lib/db.js';
import { send, readJson, visitor, tooMany, hit, samePassword } from './_lib/http.js';

export default async function handler(req, res) {
  try {
    const who = visitor(req);
    if (await tooMany(who, 'login', 10, 15)) return send(res, 429, { error: 'Too many wrong passwords. Wait 15 minutes.' });
    const ok = samePassword((req.headers.authorization || '').replace(/^Bearer /, ''));
    if (ok === null) return send(res, 503, { error: 'Set ADMIN_PASSWORD (12 characters or more) in Vercel first.' });
    if (!ok) { await hit(who, 'login'); return send(res, 401, { error: 'Wrong password.' }); }

    if (req.method === 'GET') {
      const status = new URL(req.url, 'http://x').searchParams.get('status') || 'waiting';
      const rows = await query(
        `SELECT id::text, page, name, body, status, reply, created_at FROM comments
         WHERE status = $1 ORDER BY created_at DESC LIMIT 200`, [status]);
      const counts = await query(`SELECT status, count(*)::int AS n FROM comments GROUP BY status`);
      return send(res, 200, { comments: rows, counts: Object.fromEntries(counts.map((c) => [c.status, c.n])) });
    }
    if (req.method !== 'POST') { res.setHeader('Allow', 'GET, POST'); return send(res, 405, { error: 'Not allowed.' }); }

    const d = await readJson(req);
    if (!d || !/^\d{1,18}$/.test(String(d.id))) return send(res, 400, { error: 'Bad request.' });
    let rows;
    if (d.action === 'approve' || d.action === 'hide') {
      rows = await query(`UPDATE comments SET status = $2 WHERE id = $1 RETURNING id`, [d.id, d.action === 'approve' ? 'approved' : 'hidden']);
    } else if (d.action === 'delete') {
      rows = await query(`DELETE FROM comments WHERE id = $1 RETURNING id`, [d.id]);
    } else if (d.action === 'reply') {                    // an empty reply removes the old one
      const reply = String(d.reply ?? '').trim().slice(0, 2000) || null;
      rows = await query(`UPDATE comments SET reply = $2, replied_at = now() WHERE id = $1 RETURNING id`, [d.id, reply]);
    } else return send(res, 400, { error: 'Unknown action.' });
    return rows.length ? send(res, 200, { ok: true }) : send(res, 404, { error: 'That comment no longer exists.' });
  } catch (e) {
    console.error('moderate:', e.message);
    return send(res, 503, { error: 'The database is not available right now.' });
  }
}
