"""Offline checks for the installed skill. Run with python3 -I tests/test_scripts.py."""
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
sys.dont_write_bytecode = True
import check_site  # noqa: E402
import scorecard  # noqa: E402


class PageCheck(unittest.TestCase):
    def rules(self, text, bot, path):
        return check_site.allowed(check_site.parse_robots(text), bot, path)

    def page(self, html, robots="", robots_status=200, headers=(), status=200, schema=False):
        def fetch(url):
            if url.endswith("/robots.txt"):
                return {"status": robots_status, "url": url, "headers": [], "text": robots}
            return {"status": status, "url": url, "headers": list(headers), "text": html}
        with mock.patch.object(check_site, "fetch", fetch):
            return check_site.check("https://shop.example/pricing", ["Free  delivery"], schema=schema)

    def test_robots_groups_and_longest_match(self):
        text = "User-agent: *\nDisallow: /\n\nUser-agent: GPTBot\nUser-agent: OAI-SearchBot\nDisallow: /a\nAllow: /a/b\n"
        self.assertFalse(self.rules(text, "Bingbot", "/"))
        self.assertTrue(self.rules(text, "OAI-SearchBot", "/"))
        self.assertFalse(self.rules(text, "oai-searchbot", "/a/c"))
        self.assertTrue(self.rules(text, "GPTBot", "/a/b"))

    def test_robots_wildcards_ties_and_empty_rules(self):
        text = "User-agent: *\nDisallow: /*.pdf$\nDisallow: /x\nAllow: /x\n"
        self.assertFalse(self.rules(text, "Googlebot", "/a.pdf"))
        self.assertTrue(self.rules(text, "Googlebot", "/a.pdf?v=2"))
        self.assertTrue(self.rules(text, "Googlebot", "/x"))
        self.assertTrue(self.rules("User-agent: *\nDisallow:\n", "Googlebot", "/"))
        self.assertTrue(self.rules("", "Googlebot", "/"))

    def test_reads_only_text_before_javascript(self):
        got = self.page("<title>Plans</title><h1>Pri<b>cing</b></h1><p>From £29.</p><p>Free delivery</p>"
                        "<script>var p = '£99'</script><a href='/contact'>Contact</a><a href='/pricing'>Here</a>")
        self.assertEqual(got["h1"], ["Pricing"])
        self.assertEqual(got["prices_before_javascript"], ["£29"])
        self.assertTrue(got["found_before_javascript"]["Free  delivery"])
        self.assertEqual(got["pages_to_read_next"], ["https://shop.example/contact"])

    def test_schema_summary_is_separate_from_buyer_text(self):
        html = """<p>Starter $29</p>
        <script type="Application/LD+JSON; charset=utf-8">
        {"@context":"https://schema.org","@graph":[{"@type":["Product","SoftwareApplication"],
        "name":"Starter","offers":[{"@type":"https://schema.org/Offer","price":"19"}]}]}</script>"""
        got = self.page(html)
        self.assertEqual(got["words_before_javascript"], 2)
        self.assertEqual(got["json_ld"], {"blocks": 1, "errors": [], "types": ["Offer", "Product", "SoftwareApplication"]})
        product, offer = self.page(html, schema=True)["json_ld"]["entities"]
        self.assertTrue(product["literal_match_in_html_text"]["name"])
        self.assertEqual(offer["path"], "$.@graph[0].offers[0]")
        self.assertFalse(offer["literal_match_in_html_text"]["price"])
        self.assertEqual(offer["absent_here"], ["priceCurrency"])

    def test_bad_blocks_do_not_hide_good_ones(self):
        html = """<script type="application/ld+json">{"@type":}</script>
        <script type="application/ld+json">{"price":NaN}</script>
        <script type="application/ld+json">[{"@type":"Offer","price":0,"priceCurrency":"USD"}]</script>
        <script type="application/json">{"@type":"Product"}</script><p>$10</p>"""
        report = self.page(html, schema=True)["json_ld"]
        self.assertEqual([e["block"] for e in report["errors"]], [1, 2])
        self.assertEqual(report["types"], ["Offer"])
        offer = report["entities"][0]
        self.assertEqual(offer["block"], 3)
        self.assertEqual(offer["absent_here"], [])
        self.assertFalse(offer["literal_match_in_html_text"]["price"])

    def test_schema_bounds_and_partial_source(self):
        graph = [{"@type":"Product","name":"Bag"}] * 21
        html = '<script type="application/ld+json">' + json.dumps(graph) + '</script>'
        report = self.page(html, schema=True)["json_ld"]
        self.assertEqual(len(report["entities"]), 20)
        self.assertTrue(report["entities_truncated"])
        self.assertTrue(self.page(html[:-9])["json_ld"]["incomplete"])
        self.assertEqual(self.page("<p>No markup</p>")["json_ld"]["blocks"], 0)

    def test_schema_preserves_references_and_nested_price(self):
        html = """<script type="application/ld+json">{"@type":"Offer","@id":"#monthly",
          "seller":{"@id":"#shop"},"priceSpecification":{"price":"29","priceCurrency":"USD"}}
          </script><p>USD 29 monthly</p>"""
        offer, price = self.page(html, schema=True)["json_ld"]["entities"]
        self.assertEqual(offer["facts"]["@id"], "#monthly")
        self.assertEqual(offer["facts"]["seller"], "#shop")
        self.assertEqual(offer["absent_here"], [])
        self.assertTrue(price["literal_match_in_html_text"]["price"])

    def test_index_and_snippet_rules(self):
        got = self.page("<meta name='robots' content='index, max-snippet:-1'>", headers=[("X-Robots-Tag", "noindex")])
        self.assertEqual(got["indexing_blocked_by"], ["header: noindex"])
        self.assertEqual(got["snippets_blocked_by"], [])

    def test_image_preview_and_scoped_rules(self):
        got = self.page('<meta name="robots" content="index, max-image-preview:none">',
                        headers=[("X-Robots-Tag", "googlebot: max-image-preview: none")])
        self.assertEqual(got["indexing_blocked_by"], [])
        self.assertEqual(got["snippets_blocked_by"], [])
        got = self.page('<meta name="robots" content="none">',
                        headers=[("X-Robots-Tag", "googlebot: max-snippet: 0")])
        self.assertEqual(got["indexing_blocked_by"], ["robots: none"])
        self.assertEqual(got["snippets_blocked_by"], ["header: googlebot: max-snippet: 0"])

    def test_unresolved_redirect(self):
        got = self.page("", status=308)
        self.assertIn("redirect", got["problem"])
        self.assertNotIn("blocked", got["problem"])

    def test_robots_challenge(self):
        got = self.page("", robots="<html>Just a moment</html>")
        for group in got["robots_txt_allows"].values():
            self.assertEqual(set(group.values()), {"unknown"})

    def test_public_offer_links(self):
        got = self.page('<a href="/agents">AI</a><a href="/es/precios">Precios</a>'
                        '<a href="/dashboard/projects/stripe-preview/mcp">App</a>'
                        '<a href="/pricing?sku=5&amp;token=private">Plans</a>')
        self.assertEqual(got["pages_to_read_next"], [
            "https://shop.example/agents", "https://shop.example/es/precios",
            "https://shop.example/pricing?sku=5"])

    def test_addresses_with_accents(self):
        self.assertEqual(check_site.plain("https://bücher.example/café?q=a b#x"),
                         "https://xn--bcher-kva.example/caf%C3%A9?q=a%20b")

    def test_failures_are_unknown_not_blocked(self):
        got = self.page("", robots_status=503, status=403)
        self.assertFalse(got["read"])
        self.assertIn("403", got["problem"])
        self.assertEqual(got["robots_txt_allows"]["search"]["Googlebot"], "unknown")


class Scorecard(unittest.TestCase):
    def row(self, run_id, **values):
        return {"run_id": run_id, "business": "Acme", "question": "best rota app", "assistant": "ChatGPT",
                "mentioned": "no", "cited": "no", "recommended": "no", **values}

    def test_shortlist_with_no_winner(self):
        row = self.row("a", mentioned="yes", brands_named="Acme, Ink Studio",
                       cited="unknown", recommended_instead="")
        self.assertIn("| ChatGPT | 1 | 1 of 1 | unknown | 0 of 1 |", scorecard.report([row], "Acme"))

    def test_name_in_question_stays_out_of_the_rate(self):
        got = scorecard.report([self.row("1"), self.row("2"),
                                self.row("3", question="Is ACME any good?", mentioned="yes")], "Acme")
        self.assertIn("| ChatGPT | 2 | 0 of 2 | 0 of 2 | 0 of 2 |", got)
        self.assertIn("| Questions with the name in them | 1 | 1 of 1 |", got)

    def test_name_must_match_a_whole_word(self):
        self.assertFalse(scorecard.names("best acmeology course", "Acme"))
        self.assertTrue(scorecard.names("acme.example reviews", "Acme"))

    def test_unknown_is_not_no(self):
        got = scorecard.report([self.row("1", cited="unknown"), self.row("2", cited="yes"),
                                self.row("3", cited="")], "Acme")
        self.assertIn("1 of 1, 2 unknown", got)

    def test_repeats_and_conflicts(self):
        got = scorecard.report([self.row("1"), self.row("1"), self.row("2"),
                                self.row("2", mentioned="yes")], "Acme")
        self.assertIn("1 answers", got)
        self.assertIn("Removed 1 repeated", got)
        self.assertIn("disagree: 2.", got)

    def test_other_business_in_the_same_answer_is_ignored(self):
        got = scorecard.report([self.row("1"), self.row("1", business="Fir", mentioned="yes")], "Acme")
        self.assertIn("| ChatGPT | 1 | 0 of 1 |", got)

    def test_outside_pages_count_once_per_answer(self):
        link = "https://www.lists.example/best?utm_source=x"
        links = f"{link}#top ; https://lists.example/best/ ; https://acme.example/a ; https://blog.rival.example/b"
        rows = [self.row(str(n), all_sources=links) for n in range(2)]
        rows.append(self.row("9", mentioned="yes", all_sources=links))
        got = scorecard.report(rows, "Acme", ["acme.example"], ["https://rival.example"])
        self.assertIn("| lists.example/best | 2 | 1 | 2 |", got)
        self.assertNotIn("acme.example/a", got)
        self.assertNotIn("rival.example/b", got)

    def test_running_total_counts_each_answer_once(self):
        a, b = "https://a.example/x", "https://b.example/y"
        sources = [f"{a} ; {b}", f"{a} ; {b}", a, b]
        got = scorecard.report([self.row(str(n), all_sources=s) for n, s in enumerate(sources)], "Acme")
        self.assertIn("| a.example/x | 3 | 1 | 3 |", got)
        self.assertIn("| b.example/y | 3 | 1 | 4 |", got)

    def test_mixed_models_and_small_samples_are_flagged(self):
        got = scorecard.report([self.row("1", model="a"), self.row("2", model="b")], "Acme")
        self.assertIn("more than one model", got)
        self.assertIn("Fewer than 20", got)
        self.assertNotIn("%", got)

    def test_rows_without_an_id_are_separate_answers(self):
        self.assertIn("| ChatGPT | 2 |", scorecard.report([self.row(""), self.row("")], "Acme"))

    def test_gap_labels_from_the_sheet_win(self):
        self.assertEqual(scorecard.gap(self.row("1", gap="Cannot serve", recommended_instead="Fir")),
                         ("cannot_serve", False))
        self.assertEqual(scorecard.gap(self.row("1", recommended="yes", gap="not_seen")), (None, False))
        self.assertEqual(scorecard.gap(self.row("1", recommended="unknown")), (None, False))

    def test_gap_worked_out_in_order(self):
        rival = {"recommended_instead": "Fir"}
        self.assertEqual(scorecard.gap(self.row("1", correct="no", cited="yes", **rival))[0], "wrong_fact")
        self.assertEqual(scorecard.gap(self.row("1", cited="yes", **rival))[0], "cited_not_chosen")
        self.assertEqual(scorecard.gap(self.row("1", mentioned="yes", **rival))[0], "named_not_chosen")
        self.assertEqual(scorecard.gap(self.row("1", **rival))[0], "not_seen")
        self.assertEqual(scorecard.gap(self.row("1", mentioned="unknown", **rival))[0], "unknown")
        self.assertEqual(scorecard.gap(self.row("1")), ("unknown", True))

    def test_gap_table_skips_branded_questions(self):
        rows = [self.row("1", recommended_instead="Fir"), self.row("2", gap="no_winner", question="who fits floors"),
                self.row("3", question="Acme prices", recommended_instead="Fir"), self.row("4", recommended="yes")]
        got = scorecard.report(rows, "Acme")
        self.assertIn("2 answers didn't recommend you. Worked out from the other columns: 1.", got)
        self.assertIn("| no_winner | 1 | 1 |", got)
        self.assertIn("| not_seen | 1 | 1 |", got)

    def test_wording_compares_matched_pairs_only(self):
        rows = [self.row("1", wording="trade", pair="sso", mentioned="yes"),
                self.row("2", wording="everyday", pair="sso"),
                self.row("3", wording="trade", pair="lonely", mentioned="yes")]
        got = scorecard.report(rows, "Acme")
        self.assertIn("1 pair(s) asked both ways", got)
        self.assertIn("| trade | 1 | 1 of 1 | 0 of 1 |", got)
        self.assertIn("| everyday | 1 | 0 of 1 | 0 of 1 |", got)
        unpaired = scorecard.report(rows[2:], "Acme")
        self.assertIn("nothing to compare", unpaired)

    def test_repeats_that_disagree_are_listed(self):
        got = scorecard.report([self.row("1a", mentioned="yes"), self.row("1b"),
                                self.row("2a", question="cheap rota", model="x"),
                                self.row("2b", question="cheap rota", model="y", mentioned="yes")], "Acme")
        self.assertIn("1 question(s) got different results when asked again under the same settings: best rota app.", got)


if __name__ == "__main__":
    unittest.main()
