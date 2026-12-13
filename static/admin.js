(() => {
  let pw = '', status = 'waiting';            // the password is kept only while this tab is open
  const $ = (s) => document.querySelector(s);
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; };
  const api = async (path, opt = {}) => {
    const r = await fetch('/api/moderate' + path, { ...opt, headers: { Authorization: 'Bearer ' + pw, 'Content-Type': 'application/json' } });
    const d = await r.json(); if (!r.ok) throw new Error(d.error); return d;
  };
  const act = async (id, action, reply) => {
    try { await api('', { method: 'POST', body: JSON.stringify({ id, action, reply }) }); await show(); }
    catch (e) { $('#note').className = 'c-msg no'; $('#note').textContent = e.message; }
  };
  async function show() {
    const d = await api('?status=' + status);
    $('#note').textContent = '';
    document.querySelectorAll('.tabs button').forEach((b) => {
      b.setAttribute('aria-pressed', b.dataset.s === status);
      b.textContent = b.dataset.s[0].toUpperCase() + b.dataset.s.slice(1) + ' (' + (d.counts[b.dataset.s] || 0) + ')';
    });
    const rows = $('#rows'); rows.textContent = '';
    if (!d.comments.length) rows.append(el('p', 'c-empty', 'Nothing here.'));
    for (const c of d.comments) {
      const item = el('article', 'c-item');
      const head = el('p', 'c-head'); const a = el('a', '', c.page); a.href = '/' + (c.page === 'home' ? 'index' : c.page) + '.html'; a.target = '_blank';
      head.append(el('b', '', c.name), a, el('span', '', new Date(c.created_at).toLocaleString('en-GB')));
      const bar = el('div', 'c-bar');
      const btn = (t, fn, cls = 'btn ghost') => { const b = el('button', cls, t); b.type = 'button'; b.onclick = fn; bar.append(b); return b; };
      if (c.status !== 'approved') btn('Approve', () => act(c.id, 'approve'), 'btn');
      if (c.status !== 'hidden') btn('Hide', () => act(c.id, 'hide'));
      // two clicks to delete, so one slip does not lose a comment
      const del = btn('Delete', () => { if (del.dataset.sure) act(c.id, 'delete'); else { del.dataset.sure = 1; del.textContent = 'Delete for good?'; } });
      const ta = el('textarea'); ta.rows = 2; ta.value = c.reply || ''; ta.placeholder = 'Write a reply (shown under the comment)'; ta.setAttribute('aria-label', 'Reply to ' + c.name);
      item.append(head, el('p', 'c-body', c.body), ta, bar);
      btn('Save reply', () => act(c.id, 'reply', ta.value));
      rows.append(item);
    }
  }
  $('#login').addEventListener('submit', async (e) => {
    e.preventDefault(); pw = e.target.elements.pw.value;
    const m = $('#login .c-msg'); m.className = 'c-msg'; m.textContent = 'Opening…';
    try { await show(); $('#login').hidden = true; e.target.reset(); $('#panel').hidden = false; }
    catch (x) { pw = ''; m.classList.add('no'); m.textContent = x.message; }
  });
  document.querySelectorAll('.tabs button').forEach((b) => b.addEventListener('click', () => { status = b.dataset.s; show().catch((e) => { $('#note').textContent = e.message; }); }));
})();
