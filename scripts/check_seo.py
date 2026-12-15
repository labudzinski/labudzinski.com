"""Audit Hugo output via loopback HTTP or recheck deployed canonical URLs with --live."""
import json
import re
import sys
import threading
import unicodedata
import xml.etree.ElementTree as ET
from datetime import datetime
from functools import partial
from html.parser import HTMLParser
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import quote, urljoin, urlsplit, unquote
from urllib.robotparser import RobotFileParser
from urllib.request import urlopen
from urllib.error import HTTPError

BASE = "https://labudzinski.com"
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
REQUIRED = {"/", "/posts/", "/kuchnia/", "/o-mnie/", "/uslugi/", "/wspolpraca/", "/projekty/", "/prywatnosc/"}
REQUIRED.update({"/en/", "/en/about/", "/en/services/", "/en/work-with-me/", "/en/projects/",
                 "/en/privacy/", "/en/projects/lemricfit/privacy/"})
BLOCK = re.compile(r"\b(noindex|nofollow|none|noarchive|nosnippet)\b", re.I)


def check(condition, *details):
    if not condition:
        raise ValueError(" ".join(map(str, details)))


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.meta, self.ids, self.refs, self.canon = {}, set(), [], []
        self.text = {"title": [], "h1": [], "h2": [], "schema": []}
        self.active = self.lang = self.refresh = ""
        self.offer_links = set()
        self.checkbox_count = 0
        self.alternates = {}
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "meta":
            key = a.get("name", a.get("property", "")).lower()
            self.meta.setdefault(key, []).append(a.get("content", ""))
            if a.get("http-equiv", "").lower() == "refresh":
                self.refresh = a["content"]
        if tag == "link" and a.get("rel") == "canonical":
            self.canon.append(a["href"])
        if tag == "link" and a.get("rel") == "alternate" and "hreflang" in a:
            check(a["hreflang"] not in self.alternates, a)
            self.alternates[a["hreflang"]] = a["href"]
        if tag in ("title", "h1", "h2") or (tag == "script" and a.get("type") == "application/ld+json"):
            self.active = "schema" if tag == "script" else tag
            self.text[self.active].append("")
        if tag == "a" and "offer-link" in a.get("class", "").split():
            self.offer_links.add(a["href"])
        if tag == "input" and "data-index" in a:
            self.search_index = a["data-index"]
        if tag == "input" and a.get("type") == "checkbox":
            self.checkbox_count += 1
        if tag == "img":
            check(all(k in a for k in ("alt", "width", "height")), a)
        for key in ("href", "src"):
            if key in a:
                self.refs.append((tag, a[key]))
        for candidate in a.get("srcset", "").split(","):
            if candidate.strip():
                self.refs.append(("source", candidate.split()[0]))

    def handle_data(self, data):
        if self.active:
            self.text[self.active][-1] += data

    def handle_endtag(self, tag):
        if tag == self.active or (tag == "script" and self.active == "schema"):
            self.active = ""

    def one(self, key):
        values = self.text.get(key, self.meta.get(key, []))
        check(len(values) == 1 and values[0].strip(), key, values)
        return values[0].strip()


def sitemap(data):
    root = ET.fromstring(data)
    check(root.tag == NS + "urlset", root.tag)
    urls = {}
    for entry in root:
        loc = entry.findtext(NS + "loc")
        check(entry.tag == NS + "url" and loc and loc.startswith(BASE + "/"), loc)
        path = urlsplit(loc).path
        check(loc == BASE + path and path.endswith("/") and path not in urls, loc)
        date = entry.findtext(NS + "lastmod")
        urls[path] = datetime.fromisoformat(date.replace("Z", "+00:00")) if date else None
    return urls


def robots(data):
    rules = RobotFileParser()
    rules.parse(data.decode().splitlines())
    return rules


def validate(page, path, titles, descriptions):
    url = BASE + path
    english = path.startswith("/en/")
    home = "/en/" if english else "/"
    check(page.lang == ("en" if english else "pl") and page.canon == [url] and not page.refresh, path, page.canon)
    check(page.one("og:url") == url and page.one("og:locale") == ("en_US" if english else "pl_PL"), path)
    for bot in ("robots", "googlebot", "bingbot"):
        check(not BLOCK.search(" ".join(page.meta.get(bot, []))), path, bot)
    check("max-image-preview:large" in page.one("robots"), path)
    title, desc = page.one("title"), page.one("description")
    check(title not in titles and desc not in descriptions, "duplicate", path, title, desc)
    titles.add(title)
    descriptions.add(desc)
    check(len(desc) >= 30 and len(page.one("h1")) >= 3, path)
    image = page.one("og:image")
    check(image.startswith(BASE + "/images/") and page.one("twitter:card"), path)
    for prefix in ("og:", "twitter:"):
        check(page.one(prefix + "title") == title and page.one(prefix + "description") == desc, path)
        check(page.one(prefix + "image") == image and page.one(prefix + "image:alt"), path)
    page.refs.append(("image", image))
    schema = json.loads(page.one("schema"))
    graph = {node["@type"]: node for node in schema["@graph"]}
    check(schema["@context"] == "https://schema.org" and graph["WebSite"]["url"] == BASE + "/", path)
    person = graph["Person"]
    check(person["url"] == BASE + ("/en/about/" if english else "/o-mnie/") and person["name"] == page.one("author"), path)
    check(any(n["@type"].endswith("Page") and n["url"] == url for n in graph.values()), path)
    if path in ("/uslugi/", "/en/services/"):
        check("CollectionPage" in graph and len(page.offer_links) >= 8, path, "missing offers")
        check(("a", "mailto:wspolpraca@lemric.com") in page.refs, path, "missing business contact")
    elif path.startswith(("/uslugi/", "/en/services/")):
        service = graph["Service"]
        check(service["provider"]["@id"] == person["@id"], path)
        check(service["mainEntityOfPage"]["@id"] == service["url"] == url, path)
        check(service["name"] == page.one("h1") and service["description"] == desc, path)
        check(graph["WebPage"]["mainEntity"]["@id"] == service["@id"], path)
        check(any(unquote(ref) == "mailto:wspolpraca@lemric.com?subject=" + service["name"]
                  for tag, ref in page.refs if tag == "a"), path, "missing service contact")
    if path in ("/o-mnie/", "/en/about/"):
        check(graph["ProfilePage"]["mainEntity"]["@id"] == person["@id"], path)
    if path != home:
        crumbs = graph["BreadcrumbList"]["itemListElement"]
        check(crumbs[0]["item"] == BASE + home and crumbs[-1]["item"] == url, path)
        for i, crumb in enumerate(crumbs, 1):
            check(crumb["position"] == i and crumb["name"], path)
            page.refs.append(("crumb", crumb["item"]))
    if re.fullmatch(r"/posts/[^/]+/", path):
        post = graph["BlogPosting"]
        check(post["url"] == url and post["headline"] == page.one("h1"), path)
        check(post["author"]["@id"] == person["@id"] and post["image"] == image, path)
        check(post["datePublished"] == page.one("article:published_time"), path)
        check(post["dateModified"] == page.one("article:modified_time"), path)
    if path == "/kuchnia/":
        check("CollectionPage" in graph, path)
    if re.fullmatch(r"/kuchnia/[^/]+/", path):
        recipe = graph["Recipe"]
        check(recipe["url"] == url and recipe["name"] == page.one("h1"), path)
        check(recipe["image"] == image and recipe["author"]["@id"] == person["@id"], path)
        check(graph["WebPage"]["mainEntity"]["@id"] == recipe["@id"], path)
        if "recipeYield" in recipe:
            check(recipe["recipeYield"], path)
        check(len(recipe["recipeIngredient"]) == page.checkbox_count > 0 and recipe["recipeInstructions"], path)
        check({"skladniki", "przygotowanie"} <= page.ids, path)
        for step in recipe["recipeInstructions"]:
            check(step["@type"] == "HowToStep" and step["name"] and step["text"], path)
            page.refs.append(("step", step["url"]))


def fetch(origin, path, mime=None):
    url = origin + path
    with urlopen(url, timeout=15) as response:
        check(response.status == 200 and response.url == url, url, response.url)
        check(not BLOCK.search(" ".join(response.headers.get_all("X-Robots-Tag", []))), url)
        check(not mime or response.headers.get_content_type() in mime, url, response.headers)
        return response.read()


def audit(origin, root=None):
    robot_lines = fetch(origin, "/robots.txt", {"text/plain"})
    rules = robots(robot_lines)
    directives = [line.strip() for line in robot_lines.decode().splitlines()
                  if line.strip() and not line.lstrip().startswith("#")]
    check(directives == ["User-agent: *", "Allow: /", "Sitemap: " + BASE + "/sitemap.xml"],
          "unexpected production robots.txt", directives)
    check(rules.site_maps() == [BASE + "/sitemap.xml"], "sitemap declaration")
    urls = sitemap(fetch(origin, "/sitemap.xml", {"application/xml", "text/xml"}))
    check(REQUIRED <= urls.keys(), "missing required routes", REQUIRED - urls.keys())
    check(not any(p.startswith("/sklep/") for p in urls), "shop in sitemap")
    articles = {p for p in urls if re.fullmatch(r"/posts/[^/]+/", p)}
    recipes = {p for p in urls if re.fullmatch(r"/kuchnia/[^/]+/", p)}
    check(recipes, "missing recipes")
    check(articles and urls["/"] and urls["/"] >= max(urls[p] for p in articles | recipes), "home lastmod")
    check(urls["/posts/"] == max(urls[p] for p in articles), "archive lastmod")
    pages, links, assets, titles, descriptions = {}, {}, set(), set(), set()
    routes = set(urls)
    if root:
        for name in ("posts", "kuchnia", "tags", "blog", "index.xml"):
            check(not (root / "en" / name).exists(), "unexpected English blog output", name)
        routes.update("/" + quote(unicodedata.normalize("NFC", str(f.relative_to(root)).removesuffix("index.html")))
                      for f in root.rglob("*.html"))
    for path in sorted(routes):
        html = fetch(origin, path, {"text/html"}).decode("utf-8")
        page = Page(html)
        check(not {"tdm-reservation", "tdm-policy", "gptbot", "claudebot", "perplexitybot", "anthropic-ai"}
              .intersection(page.meta), "old AI metadata", path)
        check("ai-policy.txt" not in html and "tdm-policy.json" not in html, "old policy links", path)
        pages[path] = page
        if page.refresh:
            check(page.canon and page.canon[0].startswith(BASE + "/"), path)
            check(path not in urls and len(page.canon) == 1 and page.refresh.endswith(page.canon[0]), path)
            continue
        if path.startswith("/tags/") or path in ("/404.html", "/en/404.html"):
            check("noindex" in page.one("robots") and path not in urls, path)
        else:
            check(path in urls, "missing from sitemap", path)
            validate(page, path, titles, descriptions)
        links[path] = set()
    for lang, home, services in (("pl", "/", "/uslugi/"), ("en", "/en/", "/en/services/")):
        search_index = pages[home].search_index
        check(re.fullmatch(rf"/search-{lang}\.[a-f0-9]+\.json", search_index), search_index)
        items = json.loads(fetch(origin, search_index, {"application/json"}))
        for item in items:
            target = urlsplit(item["url"])
            check(item["title"] and not target.netloc and target.path in urls, "search result", item)
            check(target.path.startswith("/en/") == (lang == "en"), "search language", item)
            check(not target.fragment or unquote(target.fragment) in pages[target.path].ids, "search fragment", item)
        offers = pages[services].offer_links
        check(offers == {p for p in urls if re.fullmatch(services + r"[^/]+/", p)}, "service URLs", lang)
        expected = articles | recipes | offers if lang == "pl" else {p for p in urls if p.startswith(home) and p != home}
        check(expected <= {item["url"] for item in items}, "incomplete search index", lang)
    for path in urls:
        page = pages[path]
        home = "/en/" if page.lang == "en" else "/"
        check(page.search_index == pages[home].search_index, "wrong search index", path)
        if path.startswith(("/posts/", "/kuchnia/")):
            check(not page.alternates, "unexpected blog translation", path)
            continue
        locale = "en-US" if page.lang == "en" else "pl-PL"
        check(set(page.alternates) == {"en-US", "pl-PL"} and page.alternates[locale] == BASE + path,
              "hreflang", path, page.alternates)
        other = urlsplit(page.alternates["pl-PL" if page.lang == "en" else "en-US"]).path
        check(other in urls and pages[other].lang != page.lang and pages[other].alternates == page.alternates
              and ("a", other) in page.refs, "translation switch", path, other)
        if page.lang == "en":
            check(all(urlsplit(ref).path != "/index.xml" for _, ref in page.refs), "Polish feed", path)
            check(not path.startswith(("/en/posts/", "/en/tags/", "/en/blog/")), path)
    for path, page in pages.items():
        for tag, ref in page.refs:
            u = urlsplit(urljoin(BASE + path, ref))
            if u.hostname not in ("labudzinski.com", "www.labudzinski.com"):
                continue
            check(u.netloc == "labudzinski.com" and u.scheme == "https", path, ref)
            dest = quote(u.path, safe="/%")
            if dest in pages:
                check(not pages[dest].refresh, "link to alias", path, ref)
                check(not u.fragment or unquote(u.fragment) in pages[dest].ids, "fragment", path, ref)
                if tag == "a" and path in links:
                    if path.startswith("/en/") and not dest.startswith("/en/"):
                        check(page.alternates.get("pl-PL") == BASE + dest, "unexpected Polish link", path, ref)
                    links[path].add(dest)
            else:
                assets.add(dest)
    feeds = {"/index.xml", "/feed.xml", "/posts/index.xml", "/tags/brandoriented/index.xml"}
    assets.update(feeds)
    for path in assets:
        data = fetch(origin, path)
        if path in feeds:
            feed = ET.fromstring(data)
            self_link = feed.find("./channel/{http://www.w3.org/2005/Atom}link[@rel='self']")
            check(self_link is not None and self_link.get("href") == BASE + path, "RSS self link", path)
            items = [item.text for item in feed.findall("./channel/item/link")]
            expected = articles
            if path == "/tags/brandoriented/index.xml":
                expected = {p for p in articles if ("a", "/tags/brandoriented/") in pages[p].refs}
            check(items and len(items) == len(expected) and set(items) == {BASE + p for p in expected},
                  "wrong RSS entries", path)
            check(b"AI training prohibited" not in data and b"ai-policy.txt" not in data, "RSS policy", path)
        if path.endswith(".css"):
            for resource in re.findall(r"url\([\"']?(/[^\"')]+)", data.decode()):
                fetch(origin, resource)
    for bot in ("Googlebot", "Bingbot", "DuckDuckBot", "GPTBot", "Google-Extended", "ClaudeBot"):
        for path in routes | assets | {"/sitemap.xml"}:
            check(rules.can_fetch(bot, BASE + path), bot, path)
    check(len({pages[p].one("og:image") for p in urls}) == len(urls), "duplicate social cards")
    reached, pending = set(), {"/"}
    while pending:
        path = pending.pop()
        reached.add(path)
        pending.update(links[path] - reached)
    check(links.keys() - reached <= {"/404.html", "/en/404.html"}, "orphan pages", links.keys() - reached)
    archive = {link for p, targets in links.items() if p == "/posts/" or p.startswith("/posts/page/")
               for link in targets if link in articles}
    check(archive == articles, "posts missing from archive", articles - archive)
    for target in ("/posts/page/2/", "/kuchnia/racuchy-z-kalafiora/"):
        sources = {p for p in urls if p != target and target in links[p]}
        check(len(sources) >= 2, "too few canonical links", target, sources)
    for missing in ("/seo-missing-72e8/", "/sklep/", "/sklep/detektywi-z-wifi/",
                    "/ai-policy.txt", "/tdm-policy.json", "/llms.txt", "/llms-full.txt"):
        try:
            fetch(origin, missing)
        except HTTPError as error:
            check(error.code == 404, error)
        else:
            raise ValueError(f"unexpected page at {missing}")
    print(f"SEO OK: {len(urls)} canonical URLs, {len(articles)} articles, "
          f"{len(routes)} HTML routes, {len(assets)} linked resources")


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def private_build(root):
    rules = robots((root / "robots.txt").read_bytes())
    check(not rules.can_fetch("Googlebot", "/") and not rules.site_maps(), root)
    check(not sitemap((root / "sitemap.xml").read_bytes()), root)
    for f in root.rglob("*.html"):
        page = Page(f.read_text(encoding="utf-8"))
        check("noindex" in page.one("robots"), f)
    print("Non-production OK:", root.name)


if __name__ == "__main__":
    if sys.argv[1:] == ["--live"]:
        audit(BASE)
    else:
        production, dev, preview = map(Path, sys.argv[1:])
        private_build(dev)
        private_build(preview)
        with HTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(production))) as server:
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                audit(f"http://127.0.0.1:{server.server_port}", production)
            finally:
                server.shutdown()
