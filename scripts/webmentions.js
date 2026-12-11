(() => {
  const status = document.getElementById('wm-status');
  const list = document.getElementById('wm-list');
  const canonical = document.querySelector('link[rel="canonical"]');
  if (!status || !list || !canonical) return;
  const target = canonical.href;
  const safe = value => { try { const u = new URL(value); return ['https:', 'http:'].includes(u.protocol) ? u.href : null; } catch { return null; } };
  fetch('https://webmention.io/api/mentions.jf2?target=' + encodeURIComponent(target), {credentials:'omit'})
    .then(r => { if (!r.ok) throw Error('Unavailable'); return r.json(); })
    .then(data => {
      const mentions = Array.isArray(data.children) ? data.children : [];
      status.textContent = mentions.length ? mentions.length + ' mention(s) from around the web.' : 'No webmentions yet.';
      for (const mention of mentions) {
        const li = document.createElement('li');
        const source = safe(mention.url || mention['wm-source']);
        const name = mention.author?.name || 'Someone on the web';
        if (source) {
          const a = document.createElement('a');
          a.href = source; a.rel = 'nofollow ugc noopener'; a.textContent = name;
          li.append(a);
        } else li.textContent = name;
        const kind = {'like-of':'liked this','repost-of':'reposted this','in-reply-to':'replied to this','bookmark-of':'bookmarked this'}[mention['wm-property']] || 'mentioned this';
        li.append(document.createTextNode(' ' + kind + '.'));
        list.append(li);
      }
    }).catch(() => { status.textContent = 'Webmentions are temporarily unavailable.'; });
})();
