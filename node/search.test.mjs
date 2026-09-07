import assert from 'node:assert/strict';
import test from 'node:test';

import { searchGoogle } from './search.mjs';

test('defaults to one URL-index request and returns the native response', async () => {
  const expectedResponse = new Response(JSON.stringify({ ok: true, urls: [] }), {
    status: 200,
    headers: { 'Content-Type': 'application/json' },
  });
  const calls = [];
  const fetchImpl = (...args) => {
    calls.push(args);
    return Promise.resolve(expectedResponse);
  };

  const response = await searchGoogle({
    url: 'https://www.google.com/search?q=test&gl=us&hl=en',
    apiKey: 'test-key',
    fetchImpl,
  });

  assert.equal(response, expectedResponse);
  assert.equal(calls.length, 1);
  assert.equal(calls[0][0], 'https://api.reserp.ai/v2/serp/urls');
  assert.deepEqual(calls[0][1], {
    method: 'POST',
    headers: {
      Authorization: 'Bearer test-key',
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      url: 'https://www.google.com/search?q=test&gl=us&hl=en',
    }),
  });
});

test('can select the structured v2 response', async () => {
  const expectedResponse = new Response(JSON.stringify({
    ok: true,
    schema_version: '2.0',
    results: { organic: [] },
  }));
  const calls = [];

  const response = await searchGoogle({
    url: 'https://www.google.com/search?q=test',
    apiKey: 'test-key',
    responseShape: 'structured',
    fetchImpl: (...args) => {
      calls.push(args);
      return Promise.resolve(expectedResponse);
    },
  });

  assert.equal(response, expectedResponse);
  assert.equal(calls.length, 1);
  assert.equal(calls[0][0], 'https://api.reserp.ai/v2/serp/structured');
});

test('rejects an unknown response shape before making a request', () => {
  let calls = 0;
  assert.throws(
    () => searchGoogle({
      url: 'https://www.google.com/search?q=test',
      apiKey: 'test-key',
      responseShape: 'unknown',
      fetchImpl: () => { calls += 1; },
    }),
    /responseShape must be urls or structured/,
  );
  assert.equal(calls, 0);
});

test('does not retry a failed response', async () => {
  const expectedResponse = new Response(
    JSON.stringify({
      ok: false,
      error: 'search_failed',
      retryable: true,
      billed: true,
      billing_source: 'prepaid',
    }),
    { status: 502 },
  );
  let calls = 0;
  const response = await searchGoogle({
    url: 'https://www.google.com/search?q=test',
    apiKey: 'test-key',
    fetchImpl: () => {
      calls += 1;
      return Promise.resolve(expectedResponse);
    },
  });

  assert.equal(response, expectedResponse);
  assert.equal(response.status, 502);
  assert.equal(calls, 1);
});
