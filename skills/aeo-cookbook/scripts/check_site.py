#!/usr/bin/env python3
"""Read public pages and report what a search crawler could use.

    python3 check_site.py https://example.com/pricing --find "single sign-on"
    python3 check_site.py https://example.com --sitemap 20

Standard library only, Python 3.8 or newer. It sends plain GET requests, changes
nothing and never pretends to be another crawler. It can't see firewall rules,
index status or what an assistant says about a business.
"""
import argparse
import html
import json
import re
import sys
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import parse_qsl, urlencode, quote, urljoin, urlsplit, urlunsplit

AGENT = "AEO-Cookbook-Check/1.2"
LIMIT = 5_000_000
BOTS = {
    "search": ["OAI-SearchBot", "Claude-SearchBot", "PerplexityBot", "Googlebot", "Bingbot"],
    "training": ["GPTBot", "ClaudeBot"],
}
BUYER_PAGES = re.compile(
    r"agents?\b|precios|tarifas|preise|pric|plan|cost|quote|book|contact|about|service|area|location|deliver|shipping|return|"
    r"faq|help|feature|integrat|security|compar|\breviews?\b|opening|hours|products?|shop|collections?|items?\b", re.I)
PRICE = re.compile(r"(?:[$£€]\s?\d[\d,.]*\d|[$£€]\s?\d|\b\d[\d,.]*\s?(?:€|USD|EUR|GBP)\b)")
SKIP = {"script", "style", "noscript", "template", "svg"}
INLINE = {"a", "abbr", "b", "bdi", "cite", "code", "data", "em", "font", "i", "mark", "s",
          "small", "span", "strong", "sub", "sup", "time", "u"}


def plain(url):
    """Write accents and spaces in the form a web request needs."""
    parts = urlsplit(url)
    host = parts.netloc if parts.netloc.isascii() else parts.netloc.encode("idna").decode()
    keep = "/%:@!$&'()*+,;=~?"
    return urlunsplit((parts.scheme, host, quote(parts.path, safe=keep), quote(parts.query, safe=keep), ""))


def fetch(url):
    """Return status, final URL, headers and text. Status 0 means no reply."""
    try:
        request = urllib.request.Request(
            plain(url), headers={"User-Agent": AGENT, "Accept": "text/html,text/plain,*/*"})
        reply = urllib.request.urlopen(request, timeout=20)
    except urllib.error.HTTPError as error:
        reply = error
    except (OSError, ValueError) as error:
        return {"status": 0, "url": url, "headers": [], "text": "", "error": str(error)}
    try:
        with reply:
            body = reply.read(LIMIT + 1)
            charset = reply.headers.get_content_charset() or "utf-8"
            status, final, headers = reply.getcode(), reply.geturl(), list(reply.headers.items())
    except OSError as error:
        return {"status": 0, "url": url, "headers": [], "text": "", "error": str(error)}
    try:
        text = body[:LIMIT].decode(charset, "replace")
    except LookupError:
        text = body[:LIMIT].decode("utf-8", "replace")
    return {"status": status, "url": final, "headers": headers, "text": text, "truncated": len(body) > LIMIT}


def parse_robots(text):
    """Return [(agents, [(allow, path)])], one entry per group."""
    groups, agents, rules = [], [], []
    for line in text.lstrip("﻿").splitlines():
        key, colon, value = line.split("#", 1)[0].partition(":")
        key, value = key.strip().lower(), value.strip()
        if not colon:
            continue
        if key == "user-agent":
            if rules:
                groups.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow") and agents:
            rules.append((key == "allow", value))
    if agents:
        groups.append((agents, rules))
    return groups


def allowed(groups, bot, path):
    """Follow RFC 9309: the bot's own groups, then *, and the longest match wins."""
    for name in (bot.lower(), "*"):
        matching = [rules for agents, rules in groups if name in agents]
        if not matching:
            continue
        best = (-1, True)
        for allow, rule in (r for rules in matching for r in rules):
            if not rule:
                continue
            rule = quote(rule, safe="/*$%?&=+,;:@!~'()[]")
            pattern = re.escape(rule).replace(r"\*", ".*")
            if pattern.endswith(r"\$"):
                pattern = pattern[:-2] + "$"
            if re.match(pattern, path):
                best = max(best, (len(rule), allow))
        return best[1]
    return True


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks, self.in_json_ld = [], False
        self.words, self.title, self.h1, self.links, self.robots = [], "", [], [], []
        self.canonical, self.skip, self.where, self.hidden_snippets = "", 0, "", 0

    def handle_starttag(self, tag, attrs):
        attrs = {k: v or "" for k, v in attrs}
        if tag == "script" and not self.skip and attrs.get("type", "").split(";")[0].strip().lower() == "application/ld+json":
            self.blocks.append("")
            self.in_json_ld = True
        self.hidden_snippets += "data-nosnippet" in attrs
        if tag in SKIP:
            self.skip += 1
        elif tag in ("title", "h1") and not self.skip:
            self.where = tag
            if tag == "h1":
                self.h1.append("")
        elif tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        elif tag == "link" and "canonical" in attrs.get("rel", "").lower().split():
            self.canonical = attrs.get("href", "")
        elif tag == "meta" and attrs.get("name", "").lower() in (
                "robots", "googlebot", "bingbot", "oai-searchbot", "claude-searchbot", "perplexitybot"):
            self.robots.append(f"{attrs['name'].lower()}: {attrs.get('content', '').lower()}")
        if tag not in INLINE:
            self.words.append(" ")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag in SKIP:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_json_ld = False
        if tag in SKIP and self.skip:
            self.skip -= 1
        if tag == self.where:
            self.where = ""
        if tag not in INLINE:
            self.words.append(" ")

    def handle_data(self, data):
        if self.in_json_ld:
            self.blocks[-1] += data
        if self.skip:
            return
        if self.where == "title":
            self.title += data
            return
        if self.where == "h1":
            self.h1[-1] += data
        self.words.append(data)


def tidy(text):
    return " ".join(text.split())


def variant_query(query):
    """Keep offer identifiers without copying tracking or session parameters."""
    keys = {"sku", "variant", "size", "color", "colour", "plan", "currency", "billing"}
    return urlencode([(k, v) for k, v in parse_qsl(query) if k.lower() in keys])


# These are useful facts to compare, not requirements for rich results.
REVIEW_FIELDS = {
    "Organization": ("name", "url"),
    "WebSite": ("name", "url"),
    "LocalBusiness": ("name", "address"),
    "Product": ("name", "offers"),
    "Offer": ("price", "priceCurrency"),
    "SoftwareApplication": ("name", "offers"),
    "Service": ("name", "provider"),
    "Article": ("headline", "author"),
    "BlogPosting": ("headline", "author"),
    "Person": ("name",),
    "ProfilePage": ("mainEntity",),
    "BreadcrumbList": ("itemListElement",),
}
FACTS = ("@id", "name", "url", "headline", "price", "priceCurrency", "availability",
         "sku", "telephone", "openingHours", "datePublished", "dateModified", "sameAs",
         "streetAddress", "addressLocality", "postalCode", "opens", "closes", "dayOfWeek",
         "provider", "publisher", "author", "brand", "seller", "offers", "priceSpecification")


def reject_constant(token):
    raise ValueError("Invalid JSON number " + token)


def nodes(value, path="$"):
    """Keep the path so that two plans or branches can be told apart."""
    if isinstance(value, list):
        for i, child in enumerate(value):
            yield from nodes(child, f"{path}[{i}]")
    elif isinstance(value, dict):
        if "@type" in value or any(k in value for k in ("price", "streetAddress", "opens", "name", "headline")):
            yield path, value
        for key, child in value.items():
            if key != "@context":
                yield from nodes(child, f"{path}.{key[:60]}")


def brief(value):
    if isinstance(value, dict):
        value = value.get("@id") or value.get("name") or value.get("@value")
    if isinstance(value, (str, int, float)):
        return str(value)[:180]
    return None


def entity_detail(block, path, node, types, text):
    fields = sorted(k for k, v in node.items() if v not in (None, "", [], {}))
    review = {k for t in types for k in REVIEW_FIELDS.get(t, ())}
    if "priceSpecification" in fields:
        review.difference_update(("price", "priceCurrency"))
    facts = {}
    for key in FACTS:
        value = node.get(key)
        if isinstance(value, list):
            value = list(filter(None, (brief(v) for v in value[:5])))
        else:
            value = brief(value)
        if value:
            facts[key] = value
    matches = {}
    for key in ("name", "headline", "price", "sku", "telephone", "streetAddress"):
        value = facts.get(key)
        if isinstance(value, str) and tidy(value):
            pattern = re.escape(tidy(value))
            if key == "price":
                pattern = r"(?<![\d.,])" + pattern + r"(?!\d|[.,]\d)"
            matches[key] = bool(re.search(pattern, text, re.I))
    return {"block": block, "path": path[:240], "types": types, "facts": facts,
            "fields": [k[:80] for k in fields[:40]], "absent_here": sorted(review.difference(fields)),
            "literal_match_in_html_text": matches}


def inspect_json_ld(blocks, text, details=False):
    report = {"blocks": len(blocks), "types": [], "errors": []}
    entities, types_seen = [], set()
    for number, raw in enumerate(blocks, 1):
        try:
            data = json.loads(raw, parse_constant=reject_constant, parse_float=str)
            if not isinstance(data, (dict, list)):
                raise ValueError("Expected an object or array")
            for path, node in nodes(data):
                kinds = node.get("@type", [])
                kinds = kinds if isinstance(kinds, list) else [kinds]
                types = [re.sub(r"^https?://schema\.org/", "", t)[:100]
                         for t in kinds if isinstance(t, str) and t.strip()]
                types_seen.update(types)
                if details:
                    if len(entities) < 20:
                        entities.append(entity_detail(number, path, node, types[:10], text))
                    else:
                        report["entities_truncated"] = True
        except (ValueError, RecursionError) as error:
            report["errors"].append({"block": number, "problem": str(error)[:150]})
    report["types"] = sorted(types_seen)[:40]
    if len(types_seen) > 40:
        report["types_truncated"] = True
    if len(report["errors"]) > 10:
        report["error_count"] = len(report["errors"])
        report["errors"] = report["errors"][:10]
    if details:
        report["entities"] = entities
    return report


def spread(links):
    """Take one link from each section in turn, so a long product menu can't crowd out help or returns."""
    sections = {}
    for link in links:
        sections.setdefault(urlsplit(link).path.strip("/").split("/")[0], []).append(link)
    order = []
    while any(sections.values()):
        for group in sections.values():
            if group:
                order.append(group.pop(0))
    return order


def price_context(text, limit=10):
    """Each price with the words around it, so billing period and plan stay attached."""
    found = []
    for match in PRICE.finditer(text):
        start, end = max(0, match.start() - 60), min(len(text), match.end() + 60)
        before, after = text[start:match.start()], text[match.end():end]
        if start:  # don't start or end on half a word
            before = before.split(" ", 1)[-1]
        if end < len(text):
            after = after.rsplit(" ", 1)[0]
        snippet = tidy(before + match.group() + after)
        if snippet not in found:
            found.append(snippet)
        if len(found) == limit:
            break
    return found


def llms_txt(origin):
    reply = fetch(origin + "/llms.txt")
    if reply["status"] == 200 and reply["text"].lstrip()[:1] != "<":
        return "present"
    if reply["status"] in (200, 404, 410):
        return "missing"
    return "unknown"


def sitemap(origin, limit, pause=1.0):
    """Read up to `limit` page addresses from the site's sitemaps, politely."""
    robots = fetch(origin + "/robots.txt")
    queue = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", robots["text"]) if robots["status"] == 200 else []
    queue = queue or [origin + "/sitemap.xml"]
    seen, pages, dated, read = set(), [], 0, []
    while queue and len(read) < 5 and len(pages) < limit:
        address = queue.pop(0)
        if address in seen:
            continue
        seen.add(address)
        time.sleep(pause)
        reply = fetch(address)
        if reply["status"] != 200:
            continue
        read.append(address)
        text = reply["text"]
        locations = [html.unescape(tidy(x)) for x in re.findall(r"<loc>\s*(.*?)\s*</loc>", text, re.S)]
        if re.search(r"<sitemapindex", text, re.I):
            queue.extend(locations)
            continue
        dated += len(re.findall(r"<lastmod>", text))
        for loc in locations:
            if len(pages) < limit and loc not in pages:
                pages.append(loc)
    return {"read": read, "pages": pages, "entries_with_lastmod": dated} if read else {"read": [], "pages": []}


def check(url, find=(), schema=False, seen=None):
    if "://" not in url:
        url = "https://" + url
    if urlsplit(url).scheme not in ("http", "https") or not urlsplit(url).netloc:
        return {"url": url, "read": False, "problem": "Not a web address."}
    reply = fetch(url)
    parts = urlsplit(reply["url"])
    origin = f"{parts.scheme}://{parts.netloc}"
    path = quote(parts.path or "/", safe="/%:@!$&'()*+,;=~") + (f"?{parts.query}" if parts.query else "")
    result = {"url": url, "final_url": reply["url"], "status": reply["status"], "read": False}

    seen = {} if seen is None else seen
    if origin not in seen:
        seen[origin] = {"robots": fetch(origin + "/robots.txt"), "llms": llms_txt(origin)}
    robots = seen[origin]["robots"]
    result["llms_txt"] = seen[origin]["llms"]
    if robots["status"] == 200:
        groups = parse_robots(robots["text"])
        looks_like_html = robots["text"].lstrip()[:1] == "<"
        if looks_like_html:
            groups = None
        result["robots_txt"] = "returned a web page, not rules" if looks_like_html else "found"
    elif 400 <= robots["status"] < 500 and robots["status"] != 429:
        groups, result["robots_txt"] = [], f"none ({robots['status']}), so nothing is blocked there"
    else:
        groups, result["robots_txt"] = None, "couldn't read it, so access is unknown"
    result["robots_txt_allows"] = {
        use: {bot: "unknown" if groups is None else "yes" if allowed(groups, bot, path) else "no" for bot in bots}
        for use, bots in BOTS.items()}

    if reply["status"] in (301, 302, 303, 307, 308):
        result["problem"] = (f"Unresolved HTTP {reply['status']} redirect. "
                             "Check the public destination manually or try Python 3.11+.")
        return result
    if reply["status"] != 200:
        result["problem"] = reply.get("error") or (
            f"The page returned {reply['status']}. This check may be blocked when real crawlers aren't.")
        return result
    kind = next((v for k, v in reply["headers"] if k.lower() == "content-type"), "")
    if kind and "html" not in kind.lower():
        result["problem"] = f"This is {kind}, not a web page."
        return result

    page = Page()
    page.feed(reply["text"])
    page.close()
    text = tidy("".join(page.words))
    directives = page.robots + [f"header: {v.lower()}" for k, v in reply["headers"] if k.lower() == "x-robots-tag"]
    # A standalone "none" means noindex, nofollow. Image preview values
    # are unrelated. Retain the original crawler scope in reported evidence.
    def rules(directive):
        body = directive.partition(":")[2].strip()
        if directive.startswith("header:"):
            body = re.sub(r"^(?!max-)[\w*-]+:\s*", "", body)
        body = re.sub(r"\s*:\s*", ":", body)
        return set(re.split(r"[,\s]+", body))

    site = parts.netloc.lower()
    site = site[4:] if site.startswith("www.") else site
    links = []
    for href in page.links:
        try:
            link = urlsplit(urljoin(reply["url"], href))
        except ValueError:
            continue
        host = link.netloc.lower()
        host = host[4:] if host.startswith("www.") else host
        if link.scheme not in ("http", "https") or re.search(
                r"/(dashboard|login|auth|account|admin)(/|$)", link.path, re.I):
            continue
        variant = variant_query(link.query)
        clean = urlunsplit((link.scheme, link.netloc, link.path, variant, ""))
        same_page = (link.path.rstrip("/") == parts.path.rstrip("/") and
                     variant == variant_query(parts.query))
        article = re.search(r"/(blog|news|articles?)/", link.path)
        if host == site and BUYER_PAGES.search(link.path) and not (same_page or article or clean in links):
            links.append(clean)
    result.update({
        "read": True,
        "title": tidy(page.title),
        "h1": [tidy(h) for h in page.h1 if tidy(h)],
        "canonical": urljoin(reply["url"], page.canonical) if page.canonical else "",
        "index_rules": directives,
        "indexing_blocked_by": [d for d in directives if rules(d) & {"noindex", "none"}],
        "snippets_blocked_by": [d for d in directives if any(
            re.fullmatch(r"nosnippet|max-snippet:\s*0", token) for token in rules(d))],
        "parts_marked_nosnippet": page.hidden_snippets,
        "json_ld": inspect_json_ld(page.blocks, text, schema),
        "words_before_javascript": len(text.split()),
        "prices_before_javascript": list(dict.fromkeys(PRICE.findall(text)))[:20],
        "prices_in_context": price_context(text),
        "found_before_javascript": {phrase: tidy(phrase).lower() in text.lower() for phrase in find},
        "pages_to_read_next": spread(links)[:15],
    })
    if result["words_before_javascript"] < 50:
        result["note"] = "Very little text. The page may need JavaScript, or it may be a bot check. Open it and look."
    if reply.get("truncated") or page.in_json_ld:
        result["json_ld"]["incomplete"] = True
    if reply.get("truncated"):
        result["note"] = "The page is very large. Only the first 5 MB was read."
    return result


def main():
    parser = argparse.ArgumentParser(description="Check what a crawler could read on public pages.")
    parser.add_argument("urls", nargs="+", metavar="URL")
    parser.add_argument("--find", action="append", default=[], metavar="TEXT",
                        help="exact words to look for before JavaScript runs; repeat for more")
    parser.add_argument("--schema", action="store_true", help="show JSON-LD entities and compare facts with HTML text")
    parser.add_argument("--sitemap", type=int, default=0, metavar="N",
                        help="also check up to N pages (at most 50) listed in the first site's sitemap, one a second")
    args = parser.parse_args()
    seen = {}
    results = [check(url, args.find, args.schema, seen) for url in args.urls[:10]]
    extra = {}
    if args.sitemap > 0 and results[0].get("final_url"):
        parts = urlsplit(results[0]["final_url"])
        extra = sitemap(f"{parts.scheme}://{parts.netloc}", min(args.sitemap, 50))
        done = {r.get("final_url", "").rstrip("/") for r in results} | {u.rstrip("/") for u in args.urls}
        for address in extra["pages"]:
            if address.rstrip("/") not in done:
                time.sleep(1)
                results.append(check(address, args.find, args.schema, seen))
    print(json.dumps({
        "pages": results,
        **({"sitemap": extra} if args.sitemap > 0 else {}),
        "llms_txt_note": "Present or missing is a fact, not a problem. Google says its AI features don't use it.",
        "not_checked": ["firewall and CDN rules", "whether the page is indexed",
                        "text added by JavaScript", "what any assistant says"],
    }, indent=2, ensure_ascii=True))
    return 0 if all(r["read"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
