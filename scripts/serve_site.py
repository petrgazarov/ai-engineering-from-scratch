#!/usr/bin/env python3
"""Serve the static curriculum site with local-development cache headers."""

from __future__ import annotations

import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class NoCacheHandler(SimpleHTTPRequestHandler):
    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()


def main() -> None:
    port = int(os.environ.get("CONDUCTOR_PORT", "8000"))
    handler = partial(NoCacheHandler, directory="site")
    server = ThreadingHTTPServer(("", port), handler)
    print(f"Serving site/ at http://localhost:{port}/ with no-cache headers")
    server.serve_forever()


if __name__ == "__main__":
    main()
