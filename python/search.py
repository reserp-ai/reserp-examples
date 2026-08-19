"""One-request Reserp example using only Python's standard library."""

from __future__ import annotations

import json
import os
import sys
from collections.abc import Callable
from typing import Any
from urllib.request import Request, urlopen

ENDPOINT = "https://api.reserp.ai/v1/serp"


def search_google(
    *,
    url: str,
    api_key: str,
    opener: Callable[[Request], Any] = urlopen,
) -> Any:
    """Make one Reserp request and return the native response unchanged."""
    request = Request(
        ENDPOINT,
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
    )
    with response:
        print(response.read().decode())

