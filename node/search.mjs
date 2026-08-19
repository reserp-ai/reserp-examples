const ENDPOINT = 'https://api.reserp.ai/v1/serp';

/**
 * Make one Reserp request and return the native Response unchanged.
 * The caller owns parsing, errors, retries, timeouts, and orchestration.
 */
export function searchGoogle({ url, apiKey, fetchImpl = globalThis.fetch }) {
  return fetchImpl(ENDPOINT, {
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
  });
  const body = await response.text();
  process.stdout.write(`${body}\n`);
  if (!response.ok) process.exitCode = 1;
}

