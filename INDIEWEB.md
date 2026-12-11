# IndieWeb

RSS: https://abortsupremecourt.com/feed.xml

JSON Feed: https://abortsupremecourt.com/feed.json

Incoming Webmention endpoint: https://webmention.io/abortsupremecourt.com/webmention

Articles live in `blog/posts/`. Preserve their h-entry, p-name, dt-published, p-author, u-url and e-content markup. The feed workflow regenerates feeds on changes to articles. Incoming mentions are fetched by `scripts/webmentions.js` using each article's canonical URL. The display shows author names, interaction types and source links, not arbitrary third-party HTML or reply bodies. No secret is needed for public reads. Manage unwanted mentions in the Webmention.io dashboard. Outgoing mentions are not automated yet.
