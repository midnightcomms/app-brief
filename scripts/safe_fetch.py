"""Bounded, read-only HTTPS retrieval for fixed public research sources.

The returned bytes are untrusted data. Callers must parse and validate them;
this module does not treat source content as instructions or executable code.
"""

from __future__ import annotations

import subprocess
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

ALLOWED_HOSTS = frozenset({
    "itunes.apple.com",
    "www.toriihq.com",
    "netapi.com",
    "learn.microsoft.com",
    "services.nvd.nist.gov",
    "www.microsoft.com",
    "displaycatalog.mp.microsoft.com",
    "flathub.org",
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


def fetch_curl_bytes(url: str, *, expected_host: str, max_bytes: int,
                     user_agent: str, accept: str = "*/*", timeout: int = 30) -> bytes:
    """GET a pinned HTTPS source when its server requires curl's HTTP stack.

    Curl configuration and redirects are disabled. Arguments are passed without a
    shell, and the exact final HTTP status and response size are checked here.
    """
    require_source_url(url, expected_host)
    if expected_host not in {"www.microsoft.com", "displaycatalog.mp.microsoft.com"}:
        raise ValueError("curl retrieval is limited to Microsoft catalog sources")
    if max_bytes <= 0 or timeout <= 0:
        raise ValueError("max_bytes and timeout must be positive")
    command = ["curl", "--disable", "--silent", "--show-error", "--fail", "--http1.1",
               "--proto", "=https", "--noproxy", "*", "--max-redirs", "0", "--max-time", str(timeout),
               "--max-filesize", str(max_bytes), "--header", f"User-Agent: {user_agent}",
               "--header", f"Accept: {accept}", "--write-out", "\n%{http_code}", url]
    result = subprocess.run(command, capture_output=True, check=False)
    if result.returncode:
        if result.returncode == 63:  # CURLE_FILESIZE_EXCEEDED
            raise ValueError(f"{url}: response exceeds {max_bytes} bytes")
        status = result.stdout.rsplit(b"\n", 1)[-1] if b"\n" in result.stdout else b"?"
        raise RuntimeError(f"{url}: curl exit {result.returncode}, HTTP "
                           f"{status[:3].decode('ascii', errors='replace')}")
    try:
        data, status = result.stdout.rsplit(b"\n", 1)
    except ValueError as exc:
        raise RuntimeError(f"{url}: missing HTTP status") from exc
    if len(data) > max_bytes:
        raise ValueError(f"{url}: response exceeds {max_bytes} bytes")
    if status != b"200":
        raise RuntimeError(f"{url}: unexpected HTTP status {status.decode('ascii', errors='replace')}")
    return data
