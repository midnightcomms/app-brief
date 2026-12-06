"""Bounded, read-only HTTPS retrieval for fixed public research sources.

The returned bytes are untrusted data. Callers must parse and validate them;
this module does not treat source content as instructions or executable code.
"""

from __future__ import annotations

from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

ALLOWED_HOSTS = frozenset({
    "itunes.apple.com",
    "www.toriihq.com",
    "netapi.com",
    "learn.microsoft.com",
    "services.nvd.nist.gov",
})


def require_source_url(url: str, expected_host: str) -> None:
    """Reject non-HTTPS, credentials, custom ports, and off-host targets."""
    if expected_host not in ALLOWED_HOSTS:
        raise ValueError(f"source host is not allowlisted: {expected_host}")
    parts = urlsplit(url)
    if (parts.scheme != "https" or parts.hostname != expected_host
            or parts.username is not None or parts.password is not None
            or parts.port not in (None, 443) or parts.fragment):
        raise ValueError(f"unexpected source URL: {url}")


class HostBoundRedirect(HTTPRedirectHandler):
    def __init__(self, expected_host: str):
        super().__init__()
        self.expected_host = expected_host

    def redirect_request(self, request, fp, code, msg, headers, newurl):
        require_source_url(newurl, self.expected_host)
        return super().redirect_request(request, fp, code, msg, headers, newurl)


def fetch_bytes(url: str, *, expected_host: str, max_bytes: int,
                user_agent: str, accept: str = "*/*", timeout: int = 30) -> bytes:
    """GET one allowlisted public resource; never send a body or credentials."""
    require_source_url(url, expected_host)
    if max_bytes <= 0:
        raise ValueError("max_bytes must be positive")
    request = Request(url, headers={"User-Agent": user_agent, "Accept": accept}, method="GET")
    opener = build_opener(ProxyHandler({}), HostBoundRedirect(expected_host))
    with opener.open(request, timeout=timeout) as response:
        require_source_url(response.geturl(), expected_host)
        if response.status != 200:
            raise RuntimeError(f"{url}: HTTP {response.status}")
        data = response.read(max_bytes + 1)
    if len(data) > max_bytes:
        raise RuntimeError(f"{url}: response exceeds {max_bytes} bytes")
    return data
