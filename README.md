# Reserp API Examples

Minimal examples for calling the [Reserp Google Search API](https://reserp.ai/) directly.

Reserp accepts a complete Google Search URL and returns the visible result blocks as structured JSON. See the [API documentation](https://reserp.ai/docs) and [OpenAPI definition](https://reserp.ai/openapi.json).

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
```

## Node.js

Requires Node.js 20 or newer.

```bash
export RESERP_API_KEY='your-api-key'
node node/search.mjs 'https://www.google.com/search?q=photonic+computing&gl=us&hl=en'
```

The exported `searchGoogle` function returns the native `Response` unchanged.

## Python

Requires Python 3.10 or newer and uses only the standard library.

```bash
export RESERP_API_KEY='your-api-key'
python3 python/search.py 'https://www.google.com/search?q=photonic+computing&gl=us&hl=en'
```

The exported `search_google` function returns the native response object unchanged. Python's standard `HTTPError` is allowed to propagate for non-2xx responses.

## Framework integrations

Submission-ready framework packages live beside this repository in the Reserp off-site launch bundle. Add links here only after their public repositories exist.

## License

MIT

