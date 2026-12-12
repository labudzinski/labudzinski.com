# Search visibility audit · 12 December 2026

The public site already served useful, crawlable Polish HTML. The strongest discoverability defect was the second archive page identifying itself as the first. Seven older entries appeared there. All seven also had their own URLs in the original sitemap. This is a conflicting discovery signal, not proof of exclusion.

The [route inventory](seo-inventory.md) records each submission candidate, its live response, local click depth, aliases and tag paths. The changes below are in the workspace. Production checks describe the original deployment at the time of the audit.

## Architecture and evidence

Hugo Extended assembles Markdown, TOML data, Go templates, CSS, local Onest fonts and plain JavaScript. The Go CLI creates and signs posts. The GitHub Actions workflow builds pull requests and pushes, deploys master pushes to GitHub Pages and then runs IndexNow and WebSub. The production base URL and CNAME select https://labudzinski.com/. The local Hugo server uses port 1313. No separate hosted staging environment, application middleware, admin routes or custom reverse proxy were found in the repository. The English language is disabled.

The live check used GET requests with TLS validation and compression, inspected raw responses before JavaScript, and compared them with a clean build of revision `469da4d`. The 177 requests yielded 172 HTTP 200 responses, four permanent redirects and one deliberate 404. This covered all 125 full HTML documents, nine legacy aliases, static assets and other discovery resources, plus variant probes. The 86 generated page-one aliases were checked locally. Detached signature files were verified locally. No 401, 403, 410 or 5xx occurred in this sample.

- HTTP apex, HTTP www, HTTPS www with the path `/posts/`, and HTTPS apex `/posts` each returned a single 301 to `https://labudzinski.com/posts/`. The target returned 200. An invented path returned HTTP 404. Direct `/404.html` returned 200 with noindex.
- The homepage, its tracking query variant and Googlebot and Bingbot user-agent samples were byte-identical. This tests response variation only. Actual verified crawler traffic requires logs or webmaster tools. No X-Robots-Tag appeared in the sampled headers.
- The sitemap was XML and robots was plain text. Search bots could fetch the pages, fonts, images, JavaScript and CSS. Specific AI and dataset crawler opt-outs and TDM policies are deliberate. There is no client-side router or hydration dependency. Analytics waits for consent. Comments use Giscus with a GitHub fallback.
- HTTPS negotiation and certificate verification succeeded. Homepage HTTP/2 delivered gzip, HTML with UTF-8, a 600-second cache lifetime and 5,045 compressed bytes. Median time to first byte across 172 successful GETs was 201 ms from one location. This was not a TLS configuration scan or a global latency study.

## Findings and disposition

| Severity | Evidence at baseline | Result in revised build |
|---|---|---|
| Critical | No confirmed sitewide crawl or indexing block | Preserved search permissions and validated every intended destination |
| High | `/posts/page/2/` repeated the first page title, description, canonical and social URL. The sitemap listed 39 of 40 candidates | Numbered archive metadata, self-referencing URLs, page-specific schema and automatic paginator sitemap entries |
| High if exposed | Robots, sitemap and regular page templates allowed indexing independently of deployment environment | Only production builds on the exact public base URL outside Hugo server qualify. Preview and development disallow crawling, mark HTML noindex and emit no sitemap entries. Drafts are excluded |
| Medium | Sitemap relied on separate cascade settings and did not check page-level noindex | A shared decision now gates robots metadata and sitemap membership. Existing tag exclusions remain. Collection dates include child changes. Page 2 has no synthetic date |
| Medium | Four tag directory URLs displayed the same full list. Some topic lists contained projects labeled as articles | Paged topic links and navigation, project labels and cross-links between the two security tag spellings. All 84 tag routes stay noindex, follow |
| Medium | Homepage was modeled as ProfilePage, About lacked that entity, some breadcrumbs skipped parents, and articles had two competing schema representations | One article graph with linked author, WebSite, page and full ancestor chain. ProfilePage on About. Project types distinguish app, site and code |
| Medium | Most pages shared a generic preview. The book excerpt's 2194×1542 image was advertised as 1200×630 | 40 distinct preview URLs with generated title cards, retained explicit artwork, accurate dimensions where supplied and book cover metadata |
| Medium | The article PNG had no reserved dimensions. Store listing deferred the only cover and used a mismatched aspect ratio | Generated responsive WebP with original fallback, explicit sizes, high priority for the first store cover and product cover |
| Medium | Profile linked out but gave little context for the projects. Several related posts could only be found through chronological or topic links | Public email and LinkedIn, practical reading paths, selected project and article links, consistent breadcrumbs and archive access |
| Medium, external | GitHub served `/_headers` as a file. Sample responses lacked the configured HSTS, framing, MIME and permissions headers | CSP and referrer metadata apply before assets. Removed ineffective header-only meta elements. Real response headers require edge configuration |
| Low | Polish-only pages emitted redundant hreflang, English archive labels and duplicate Googlebot settings | Alternatives appear only for translations. Polish titles and one generic robots policy avoid conflicts |
| Low, external | Legacy Hugo aliases return 200 plus immediate refresh. Explicit index.html and query variants can return 200 | Canonical targets remain clean, aliases have accessible destination links and are excluded from submission. Server-level permanent redirects for legacy paths would require a configurable host |

## AI policies and search

The live llms.txt restricted the description of indexing to link discovery, while ai-policy.txt explicitly allowed search result snippets. The revised notice matches the existing permission. The text mismatch was not a demonstrated Google indexing blocker. [Google Search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) says Search does not use llms.txt as a special discovery file. [Google-Extended](https://developers.google.com/crawling/docs/google-extended) does not determine Google Search inclusion or ranking.

The site deliberately blocks OAI-SearchBot and PerplexityBot. This limits AI search exposure. [OpenAI documents separate controls](https://developers.openai.com/api/docs/bots) for search and model training. Allowing AI answer retrieval would require an editorial decision about the existing restrictions on retrieval and reuse. No AI crawler permissions were changed.

## Editorial review

All 27 posts had nonempty static bodies, their own summaries and an author byline. The corpus ranges from a short personal update to a long essay. The archive combines first-person infrastructure and software notes, security commentary, books and personal writing. A short author update can serve a reader without expansion. The signed sources were retained and all 27 signatures verified with the published keys. Signature presence alone no longer displays a claim of successful verification. This audit did not independently verify every technical, incident or legal claim in the articles.

The site privacy page and LemricFit policy serve distinct audiences and were retained as public reference pages. The shop and the book detail have different browsing and purchase purposes. Removed a repeated plot introduction. No category pages, translated mirrors, reviews, credentials or new speculative articles were created.

### Priorities for future writing

1. Pair the MacBook backup walkthrough with an actual restoration exercise. Record elapsed time, integrity checks, failure points and what changed afterward.
2. Document a Batch Request integration with measured latency and partial failures. Explain where batching helps and where separate requests are clearer.
3. Walk through a public DataLeakTracker record, distinguishing first reports, primary sources, later corrections and unresolved facts. Add primary-source references and dated update notes to the existing incident analyses during author review.
4. Illustrate the LemricFit data lifecycle with an author-verified diagram of storage, export and deletion. Link to the existing policy.
5. Give longer personal essays editorial section headings where the author agrees. Re-sign any modified source. Normalize future tag spelling at publication, keeping both historical paths usable.

## Validation and release

- Clean builds passed with Hugo Extended 0.163.3 from CI and installed 0.169.0. The SEO check passed for 220 HTML routes, 40 canonical destinations, 27 articles and 62 linked resources. The link graph reaches every indexable page within three clicks without relying on noindex pages. Development and preview guards passed.
- The standard-library validator checks HTTP status and headers, robots permissions, XML, RSS links, metadata uniqueness, H1, internal links and fragments, image attributes and JSON-LD parsing and graph relationships. These are local assertions, not a Google rich-result eligibility verdict.
- Go tests, 17 frontend tests and signature verification passed. Static accessibility checks on 220 documents went from 95 missing-main notices on aliases and three ambiguous Go labels to zero findings. Static checks do not certify WCAG conformance.
- Main CSS went from 45,137 to 39,452 bytes before compression. The three first-party scripts total 12,612 bytes versus 12,269 originally, including the navigation fallback. Both Polish font subsets preload with swap. Syntax CSS remains conditional. The 4,183,520-byte illustration now offers 17,590 and 55,092-byte WebPs. The 173,148-byte app logo now has a 5,092-byte alternative. No image sitemap was warranted for this small, directly linked collection.

### Reproduce

Run `make check-seo` for clean temporary builds and local HTTP validation, `make check-frontend`, `go test ./...` and `make verify-posts` with the public key in the verification keyring. CI validates the actual generated Pages artifact before upload. The checks use Python 3.9+ and the existing toolchain. A network sandbox must permit loopback binding.

After deployment, run `python3 scripts/check_seo.py --live` to validate the public sitemap URLs and linked resources against the new expectations. Recheck variants and crawler headers after caches refresh. Submit [sitemap.xml](https://labudzinski.com/sitemap.xml) to Search Console and Bing Webmaster Tools. Inspect the homepage, archive pages 1 and 2, About and a sample of older articles first. Use the [full inventory](seo-inventory.md) for the remaining URLs. No deployment, submission or account change was made during this audit.

### External follow-up

- Keep previews behind access control. A robots block can prevent a crawler from reading a noindex tag and does not provide confidentiality. Do not copy production output to a public preview host.
- If an edge proxy is available, set framing protections, MIME sniffing protection, a reviewed permissions policy and HSTS after confirming domain coverage. Test redirects against the legacy inventory, preserve path and query routing, and use long immutable caching only on fingerprinted assets.
- Check Search Console for submitted versus discovered URLs, selected canonicals, crawl failures, actual rendered HTML, manual actions and indexing exclusions. Look at Bing diagnostics and authenticated CDN logs if available. A successful response or sitemap submission cannot establish inclusion or ranking.

## Browser measurements

Chromium ran against loopback builds in a 390 × 844 viewport with third-party requests blocked. Each row represents one unthrottled sample from the final comparison. Earlier runs varied. The figures verify rendering behavior and cannot predict production speed.

| Path | Original LCP | Revised LCP | Original CLS | Revised CLS |
|---|---:|---:|---:|---:|
| / | 128 ms | 48 ms | 0 | 0 |
| /posts/moja-spowiedz/ | 72 ms | 52 ms | 0 | 0 |
| /sklep/ | 64 ms | 48 ms | 0.0079 | 0 |
| /posts/nowa-ksiazka-wstep/ | 72 ms | 44 ms | 0 | 0 |

All four pages fit the viewport. The largest observed mobile menu interaction duration was 48 ms in both builds. A single interaction does not measure field INP. With JavaScript disabled, the menu was visible and ordinary links reached all seven posts on archive page 2. A new regression test covers failure of the deferred script. Confirm the 75th percentile targets of LCP at most 2.5 seconds, CLS at most 0.1 and INP at most 200 ms with field data when available.

## Changed files

- `.github/workflows/gh-pages.yml`
- `Makefile`
- `content/_index.md`
- `content/o-mnie/_index.md`
- `content/projekty/_index.md`
- `content/sklep/_index.md`
- `content/sklep/detektywi-z-wifi/index.md`
- `data/related.toml`
- `docs/seo-audit.md`
- `docs/seo-inventory.md`
- `hugo.toml`
- `layouts/_default/single.html`
- `layouts/_markup/render-image.html`
- `layouts/alias.html`
- `layouts/index.html`
- `layouts/index.llms.txt`
- `layouts/partials/article_breadcrumb.html`
- `layouts/partials/giscus.html`
- `layouts/partials/google_analytics.html`
- `layouts/partials/head.html`
- `layouts/partials/head/assets.html`
- `layouts/partials/jsonld.html`
- `layouts/partials/pagination.html`
- `layouts/partials/pgp_signature.html`
- `layouts/partials/post_feed_item.html`
- `layouts/partials/post_list_term.html`
- `layouts/partials/project_brand.html`
- `layouts/partials/related.html`
- `layouts/partials/security/headers.html`
- `layouts/partials/seo/crumbs.html`
- `layouts/partials/seo/description.html`
- `layouts/partials/seo/hreflang.html`
- `layouts/partials/seo/indexable.html`
- `layouts/partials/seo/og-image.html`
- `layouts/partials/seo/production.html`
- `layouts/partials/seo/robots.html`
- `layouts/partials/seo/title.html`
- `layouts/partials/shop_product_card.html`
- `layouts/partials/shop_products.html`
- `layouts/partials/site_hero.html`
- `layouts/partials/site_nav.html`
- `layouts/partials/social/og.html`
- `layouts/partials/social/twitter.html`
- `layouts/posts/list.html`
- `layouts/posts/single.html`
- `layouts/projekty/single.html`
- `layouts/robots.txt`
- `layouts/sitemap.xml`
- `layouts/sklep/single.html`
- `layouts/tags/taxonomy.html`
- `layouts/tags/term.html`
- `scripts/check-frontend.mjs`
- `scripts/check-seo.sh`
- `scripts/check_seo.py`
- `static/js/site.js`
- `static/js/theme-init.js`
