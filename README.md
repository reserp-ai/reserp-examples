# Reserp API Examples

Minimal examples for calling the [Reserp Google Search API](https://reserp.ai/) directly.

Reserp v2 accepts a complete Google Search URL and offers two response shapes:

- [`POST /v2/serp/search`](https://reserp.ai/docs/search) returns flat, page-ordered, deduplicated entries in `results[]`.
- [`POST /v2/serp/structured`](https://reserp.ai/docs/structured) returns typed, page-ordered SERP blocks in `blocks[]`.

The examples default to Search. Pass `structured` as the optional second command-line argument for structured results. The [canonical OpenAPI definition](https://reserp.ai/openapi.json) documents both contracts.

## Design

These examples intentionally treat Reserp as a primitive:

- one invocation makes one HTTP request;
- the API key is sent as a bearer token;
- the response is not filtered or reshaped;
- errors are not retried;
- there is no timeout, concurrency, caching, queue, or pagination policy.

Your application remains responsible for all operational policy.

## cURL

```bash
export RESERP_API_KEY='your-api-key'
./curl/search.sh 'https://www.google.com/search?q=photonic+computing&gl=us&hl=en'

# Structured results
./curl/search.sh 'https://www.google.com/search?q=photonic+computing&gl=us&hl=en' structured
```

## Node.js

Requires Node.js 20 or newer.

```bash
export RESERP_API_KEY='your-api-key'
node node/search.mjs 'https://www.google.com/search?q=photonic+computing&gl=us&hl=en'

# Structured results
node node/search.mjs 'https://www.google.com/search?q=photonic+computing&gl=us&hl=en' structured
```

The exported `searchGoogle` function returns the native `Response` unchanged.

## Python

Requires Python 3.10 or newer and uses only the standard library.

```bash
export RESERP_API_KEY='your-api-key'
python3 python/search.py 'https://www.google.com/search?q=photonic+computing&gl=us&hl=en'

# Structured results
python3 python/search.py 'https://www.google.com/search?q=photonic+computing&gl=us&hl=en' structured
```

The exported `search_google` function returns the native response object unchanged. Set `response_shape="structured"` to select the structured endpoint. Python's standard `HTTPError` is allowed to propagate for non-2xx responses.

## Pagination

Successful responses include `pagination.next_url`. Send that value back as the next request body's `url`; do not derive an offset from `results.length`, `blocks.length`, or a block's item count.

## Migrating from v1

The stable v2 Search response uses a flat `results[]` array. It also renames v1's `url` to `request.url`, `finalUrl` to `page.url`, `pagination.nextUrl` to `pagination.next_url`, and `billingSource` to `billing_source`. Ranking workflows should use the structured endpoint and consume page-ordered `blocks[]`.

## Worked research example

[Saffron supplier research](examples/saffron-supplier-research/) combines a Reserp discovery request with a reproducible comparison of ten dated listings from [CleanSaffron's saffron catalogue](https://cleansaffron.com/#grades). It includes source URLs, price bounds, harvest labels, a notebook and an importable Postman collection. Developed in partnership with CleanSaffron. The offline comparison needs no API key.

## License

MIT
