"""Contract tests for the minimal Python example."""

from __future__ import annotations

import json
import unittest

from search import search_google


class FakeResponse:
    pass


class SearchGoogleTest(unittest.TestCase):
    def test_defaults_to_one_search_request_and_native_response(self) -> None:
        expected_response = FakeResponse()
        requests = []

        def opener(request):
            requests.append(request)
            return expected_response

        response = search_google(
            url="https://www.google.com/search?q=test&gl=us&hl=en",
            api_key="test-key",
            opener=opener,
        )

        self.assertIs(response, expected_response)
        self.assertEqual(len(requests), 1)
        self.assertEqual(
            requests[0].full_url,
            "https://api.reserp.ai/v2/serp/search",
        )
        self.assertEqual(requests[0].method, "POST")
        self.assertEqual(
            json.loads(requests[0].data),
            {"url": "https://www.google.com/search?q=test&gl=us&hl=en"},
        )
        self.assertEqual(requests[0].get_header("Authorization"), "Bearer test-key")

    def test_can_select_structured_response(self) -> None:
        expected_response = FakeResponse()
        requests = []

        response = search_google(
            url="https://www.google.com/search?q=test",
            api_key="test-key",
            response_shape="structured",
            opener=lambda request: requests.append(request) or expected_response,
        )

        self.assertIs(response, expected_response)
        self.assertEqual(len(requests), 1)
        self.assertEqual(
            requests[0].full_url,
            "https://api.reserp.ai/v2/serp/structured",
        )

    def test_rejects_unknown_response_shape_before_request(self) -> None:
        calls = 0

        def opener(_request):
            nonlocal calls
            calls += 1

        with self.assertRaisesRegex(ValueError, "search.*structured"):
            search_google(
                url="https://www.google.com/search?q=test",
                api_key="test-key",
                response_shape="unknown",
                opener=opener,
            )

        self.assertEqual(calls, 0)

    def test_transport_exception_is_unchanged_and_not_retried(self) -> None:
        expected = RuntimeError("transport failure")
        calls = 0

        def opener(_request):
            nonlocal calls
            calls += 1
            raise expected

        with self.assertRaises(RuntimeError) as caught:
            search_google(
                url="https://www.google.com/search?q=test",
                api_key="test-key",
                opener=opener,
            )

        self.assertIs(caught.exception, expected)
        self.assertEqual(calls, 1)


if __name__ == "__main__":
    unittest.main()
