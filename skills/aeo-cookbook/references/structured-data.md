# Does the markup tell the same story as the page?

Start with the fact that matters to the buyer. A valid block of JSON-LD can still give last year's price.

## Read the page

Compare what a visitor sees with the initial HTML and the [Schema.org](https://schema.org/) markup. For a public URL, run this from the skill folder.

```sh
python3 scripts/check_site.py https://example.com/pricing --schema
```

Without Python, search the page source for `application/ld+json`. If you have only a snippet, check it and say which facts still need confirmation. If you already have a [saved scan](bloomiro.md#structured-data), use it to locate the issue.

- **Can you read it?** Look at `json_ld.errors` and the block number. If the read is incomplete, check the full source before calling anything broken. Zero blocks means none found in the initial HTML. Look for JavaScript, Microdata or RDFa if that matters.
- **What does it describe?** Follow the entity path and any `@id` references across blocks. Check that the product, publisher, provider and official profiles belong together. Two blocks can describe the same thing. Look for conflicting facts before suggesting removal.
- **Does it agree?** Match the exact branch, plan, billing period, currency or variant. A literal text match can come from another offer or hidden text. A missed match can be a formatting difference. Verify the visible page and current terms before reporting a conflict.

The checker reads common JSON-LD shapes, including arrays and `@graph`. It shows up to 20 entities with selected values. It doesn't execute JavaScript, resolve remote contexts or validate every Schema.org rule.

## Choose what fits

Use the most specific accurate type. These are examples. Treat `absent_here` as a prompt to look closer. A field may be optional, supplied by a linked entity or irrelevant to this page.

| Page | Types to consider | What to compare |
|---|---|---|
| Company or site | `Organization`, `WebSite` | Name, official URL and identity |
| Software | `SoftwareApplication`, `Offer` | App, plan, price and currency |
| Shop | `Product`, `Offer` | Variant, price and availability |
| Branch or service | `LocalBusiness` or a subtype, `Service` | Address, hours, provider and area |
| Article or author | `Article`, `BlogPosting`, `ProfilePage`, `Person` | Headline, byline and dates |
| Navigation | `BreadcrumbList` | Page hierarchy and links |

## Give the smallest useful fix

Quote both values and name the affected URL and field. If the truth is unclear, say what would settle it. Never invent prices, ratings, reviews or relationships.

Suppose the Starter plan and checkout both show USD 29 monthly. The same monthly offer at `$.offers[0].price` says 19. Change that offer's price to 29 in the template that produces it. Keep the existing ID and other fields. Leave a separate annual offer alone.

When asked for code, give a corrected JSON-LD block or a clearly labelled patch using verified values. Say where it belongs. Fix the existing source to avoid duplicate markup. If the page is wrong too, correct the visible wording alongside it. Leave accurate pages alone.

Check the result in the [Schema.org validator](https://validator.schema.org/). For a supported Google feature, also use the [Rich Results Test](https://search.google.com/test/rich-results). Say which checks actually ran. After publication, compare the live values again. [Google requires no special AI schema](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). A markup fix alone can't establish why an assistant gave an answer or promise a citation.
