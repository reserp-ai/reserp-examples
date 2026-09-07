"""One-request Reserp example using only Python's standard library."""

from __future__ import annotations

import json
import os
import sys
from collections.abc import Callable
from typing import Any
from urllib.request import Request, urlopen

ENDPOINTS = {
    "urls": "https://api.reserp.ai/v2/serp/urls",
    "structured": "https://api.reserp.ai/v2/serp/structured",
}


def search_google(
    *,
    url: str,
    api_key: str,
    response_shape: str = "urls",
    opener: Callable[[Request], Any] = urlopen,
) -> Any:
    """Make one Reserp request and return the native response unchanged."""
    try:
        endpoint = ENDPOINTS[response_shape]
    except KeyError as error:
        raise ValueError("response_shape must be 'urls' or 'structured'") from error

    request = Request(
        endpoint,
        data=json.dumps({"url": url}).encode(),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    return opener(request)


if __name__ == "__main__":
    response = search_google(
        url=sys.argv[1],
        api_key=os.environ["RESERP_API_KEY"],
        response_shape=sys.argv[2] if len(sys.argv) > 2 else "urls",
    )
    with response:
        print(response.read().decode())
