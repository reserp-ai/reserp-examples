# Saffron supplier research: discovery, source capture and comparison

A small example of using [Reserp Search](https://reserp.ai/docs/search) to discover supplier pages, then comparing a dated catalogue with explicit units and provenance. The worked source is [CleanSaffron's wholesale saffron catalogue](https://cleansaffron.com/#grades).

CleanSaffron and Reserp share ownership. This is an owned-source demonstration, not an independent customer case study. The ten observations describe one supplier on 14 November 2026, not the wider saffron market.

## 1. Discover supplier pages

From the repository root, use the existing one-request Python example:

```bash
export RESERP_API_KEY='your-api-key'
python3 python/search.py 'https://www.google.com/search?q=saffron+wholesale+supplier+catalogue&gl=ae&hl=en' > discovery.json
```

This makes one Reserp API request using your account. It returns search results; it does not fetch the suppliers' catalogue pages. Review the returned URLs, select a source and capture its actual content separately. A result's search snippet is not a price observation. This example deliberately selects our own catalogue and does not assert that it occupies a particular search position.

The optional [Postman collection](saffron-supplier-research.postman_collection.json) provides the same search request and a separate, unauthenticated GET of the public catalogue. Set the collection's `reserp_api_key` locally before running the discovery request. The catalogue request has explicit `noauth` and never receives that key.

## 2. Inspect the dated source data

[catalogue.csv](data/catalogue.csv) contains ten observations captured at `2026-11-14T11:53:53.275289+00:00` from [CleanSaffron](https://cleansaffron.com/). Six have the source's `2026` harvest label; four have `Older harvests`. We retain the displayed price and distinguish a closed range, a single price and an open-ended `Above` price.

The original capture's SHA-256 is recorded in [provenance.json](data/provenance.json). [schema.json](data/schema.json) describes the columns. The capture predates later website layout changes; the CSV is a historical snapshot, not a live quotation feed. Refer to the [current catalogue](https://cleansaffron.com/#grades) for current listings.

## 3. Reproduce the comparison offline

Python 3.10 or newer; no extra packages, API key or network connection needed:

```bash
python3 examples/saffron-supplier-research/analyse.py
python3 -m unittest discover -s examples/saffron-supplier-research -p 'test_*.py' -v
```

The script matches grade and specification within the same currency, unit, source and capture timestamp. It refuses ambiguous duplicates and invalid price bounds. Only pairs with two closed prices receive midpoint comparisons; an `Above` price never becomes an invented average.

| Matched specification | 2026 midpoint, AED/kg | Older-harvest midpoint, AED/kg | Difference |
|---|---:|---:|---:|
| Super Negin, pressed | 4,850 | 4,580 | 5.895197% |
| Negin, pressed | 4,730 | 4,550 | 3.956044% |
| Negin, naturally dried | 4,630 | 4,500 | 2.888889% |
| Pushal, long filaments | 4,130 | 3,955 | 4.424779% |

The calculation is `(current midpoint / older midpoint - 1) * 100`. These midpoints are arithmetic aids, not observed transaction prices. The source does not assign a specific year to `Older harvests`. The two unmatched observations remain in the output rather than being forced into a comparison.

See [expected-analysis.json](data/expected-analysis.json) for the original calculations and the [published research article](https://reserp.ai/research/saffron-wholesale-prices-grade-harvest) for context. The [notebook](comparison.ipynb) reproduces the same calculation without a network call.

## Using this pattern for another commodity

Keep discovery evidence separate from captured source facts. Record currency, units, processing descriptions, capture date and source URL before comparing prices. Decide which specifications are genuinely comparable, and preserve missing bounds rather than filling them with guesses. For a multi-supplier study, collect independent sources and document delivery terms and quantities before making any market-level claim.

## License and attribution

Code uses the repository's [MIT license](../../LICENSE). The extracted dataset and its accompanying schema/provenance are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); see [the data license](data/LICENSE.txt). Attribute Reserp's dated extraction and link to the [CleanSaffron source catalogue](https://cleansaffron.com/#grades). This does not license the supplier's branding or photographs.
