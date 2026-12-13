/* CodeClass: questions and comments under each lesson. Text is always added as plain text, never as HTML. */
(() => {
  const box = document.querySelector('.comments');
  if (!box) return;
  const page = box.dataset.page;
  const list = box.querySelector('.c-list');
  const form = box.querySelector('form');
  const msg = box.querySelector('.c-msg');
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; };
  const when = (d) => new Date(d).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });

  async function load() {
    try {
      const r = await fetch('/api/comments?page=' + encodeURIComponent(page));
      const d = await r.json();
      if (!r.ok) throw new Error(d.error);
      list.textContent = '';
      if (!d.comments.length) list.append(el('p', 'c-empty', 'No comments yet. Ask the first question!'));
      for (const c of d.comments) {
        const item = el('article', 'c-item');
        const head = el('p', 'c-head'); head.append(el('b', '', c.name), el('span', '', when(c.created_at)));
        item.append(head, el('p', 'c-body', c.body));
        if (c.reply) {
          const rep = el('div', 'c-reply'); rep.append(el('b', '', 'Reply from ' + box.dataset.author), el('p', 'c-body', c.reply));
          item.append(rep);
        }
        list.append(item);
      }
    } catch { list.textContent = ''; list.append(el('p', 'c-empty', 'Comments could not be loaded right now.')); }
  }

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const btn = form.querySelector('button'); btn.disabled = true;
    msg.className = 'c-msg'; msg.textContent = 'Sending…';
    try {
      const f = new FormData(form);
      const r = await fetch('/api/comments', { method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ page, name: f.get('name'), body: f.get('body'), website: f.get('website') }) });
      const d = await r.json();
      if (!r.ok) throw new Error(d.error);
      form.elements.body.value = '';
      msg.classList.add('ok'); msg.textContent = 'Thank you! Your comment will appear here after it has been checked.';
    } catch (err) {
      msg.classList.add('no'); msg.textContent = err instanceof SyntaxError || err instanceof TypeError ? 'Could not send it. Please check your connection and try again.' : err.message;
    } finally { btn.disabled = false; }
  });

  // only ask the database when the student actually scrolls near the comments
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((es) => { if (es.some((x) => x.isIntersecting)) { io.disconnect(); load(); } }, { rootMargin: '400px' });
    io.observe(box);
  } else load();
})();
