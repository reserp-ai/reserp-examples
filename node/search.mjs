const ENDPOINTS = {
  search: 'https://api.reserp.ai/v2/serp/search',
  structured: 'https://api.reserp.ai/v2/serp/structured',
};

/**
 * Make one Reserp request and return the native Response unchanged.
 * The caller owns parsing, errors, retries, timeouts, and orchestration.
 */
export function searchGoogle({
  url,
  apiKey,
  responseShape = 'search',
  fetchImpl = globalThis.fetch,
}) {
  const endpoint = ENDPOINTS[responseShape];
  if (!endpoint) throw new RangeError('responseShape must be search or structured');

  return fetchImpl(endpoint, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${apiKey}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ url }),
  });
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const response = await searchGoogle({
    url: process.argv[2],
    apiKey: process.env.RESERP_API_KEY,
    responseShape: process.argv[3] ?? 'search',
  });
  const body = await response.text();
  process.stdout.write(`${body}\n`);
  if (!response.ok) process.exitCode = 1;
}
