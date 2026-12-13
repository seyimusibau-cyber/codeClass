import { createHmac, createHash, timingSafeEqual } from 'node:crypto';
import { query } from './db.js';

export function send(res, status, data) {
  res.statusCode = status;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.end(JSON.stringify(data));
}

export async function readJson(req, limit = 10_000) {
  if (!/^application\/json\b/i.test(req.headers['content-type'] || '')) return null;
  if (req.body !== undefined) return req.body && typeof req.body === 'object' ? req.body : null;   // parsed by Vercel
  let raw = '';
  for await (const chunk of req) { raw += chunk; if (raw.length > limit) return null; }
  try { const d = JSON.parse(raw); return d && typeof d === 'object' ? d : null; } catch { return null; }
}

// A code for "the same visitor today". It cannot be turned back into an IP address and changes every day.
export function visitor(req) {
  const ip = String(req.headers['x-real-ip'] || req.headers['x-forwarded-for'] || req.socket?.remoteAddress || '').split(',')[0].trim();
  const secret = process.env.ADMIN_PASSWORD || process.env.DATABASE_URL || 'local';
  return createHmac('sha256', secret).update(`${new Date().toISOString().slice(0, 10)}|${ip}`).digest('hex').slice(0, 32);
}

export async function tooMany(who, kind, max, minutes) {
  const [r] = await query(
    `SELECT count(*)::int AS n FROM comment_hits WHERE who = $1 AND kind = $2 AND at > now() - make_interval(mins => $3::int)`,
    [who, kind, minutes]);
  return r.n >= max;
}

export async function hit(who, kind) {
  await query(`INSERT INTO comment_hits (who, kind) VALUES ($1, $2)`, [who, kind]);
  await query(`DELETE FROM comment_hits WHERE at < now() - interval '2 days'`);
}

export function samePassword(given) {
  const real = process.env.ADMIN_PASSWORD || '';
  if (real.length < 12) return null;                      // not set up (or too short to be safe)
  const h = (s) => createHash('sha256').update(String(s)).digest();
  return timingSafeEqual(h(given), h(real));
}
