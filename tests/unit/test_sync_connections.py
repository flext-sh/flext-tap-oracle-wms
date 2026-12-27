"""Connections that a tap sync leaves behind, measured by a loopback WMS peer.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Generator
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from queue import Queue
from threading import Thread
from typing import override

import pytest

from tests import FlextTapOracleWms, FlextTapOracleWmsSettings, c, e, p, tm


class TestsFlextTapOracleWmsSyncConnections:
    """A sync closes every connection that it opens."""

    @staticmethod
    @contextmanager
    def _peer(
        opened: list[str], closed: Queue[str], *, refused: str = ""
    ) -> Generator[str]:
        """Serve one empty ``inventory`` entity and keep every connection open.

        ``opened`` and ``closed`` receive one item for each connection: when the
        peer accepts it, and when the tap closes it. The peer answers 404 to the
        path ``refused``.

        Yields:
            The base URL of the peer.

        """
        payload = b'{"entities":["inventory"],"data":[]}'

        class Handler(BaseHTTPRequestHandler):
            """Answer the discovery and the entity data calls."""

            protocol_version = "HTTP/1.1"

            @override
            def setup(self) -> None:
                """Record the accepted connection."""
                opened.append(str(self.client_address))
                super().setup()

            @override
            def finish(self) -> None:
                """Record the connection that the tap closed."""
                super().finish()
                closed.put(str(self.client_address))

            def do_GET(self) -> None:
                """Return one document that serves both calls."""
                path = self.path.partition("?")[0]
                self.send_response(404 if path == refused else 200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

        with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
            # The default poll makes every shutdown wait up to half a second.
            thread = Thread(target=server.serve_forever, args=(0.01,), daemon=True)
            thread.start()
            try:
                yield f"http://127.0.0.1:{server.server_port}"
            finally:
                server.shutdown()
                thread.join()

    @staticmethod
    def _tap(base_url: str, catalog: p.Meltano.SingerCatalog) -> FlextTapOracleWms:
        """Build the tap of one loopback peer.

        Returns:
            The tap under test.

        """
        return FlextTapOracleWms.from_settings(
            FlextTapOracleWmsSettings.model_validate({
                "TapOracleWms": {
                    "base_url": base_url,
                    "username": "test_user",
                    "password": c.Tests.CREDENTIAL,
                },
            }),
            catalog=catalog,
        )

    @staticmethod
    def _all_closed(opened: list[str], closed: Queue[str]) -> None:
        """Assert that the peer saw the end of every connection it accepted."""
        tm.that(opened, empty=False)
        tm.that(sorted(closed.get(timeout=1) for _ in opened), eq=sorted(opened))

    def test_a_finished_sync_leaves_no_connection(
        self, sample_catalog: p.Meltano.SingerCatalog
    ) -> None:
        """The connections end with the sync, not with the life of the tap."""
        opened: list[str] = []
        closed: Queue[str] = Queue()
        with self._peer(opened, closed) as base_url:
            tap = self._tap(base_url, sample_catalog)
            _ = tap.execute()

            self._all_closed(opened, closed)
            tm.that(tap.name, eq="flext-tap-oracle-wms")

    @pytest.mark.parametrize(
        ("refused", "error", "message"),
        [
            ("/entities", e.ConfigurationError, "discovery failed"),
            (
                "/entities/inventory",
                e.OperationError,
                "Failed to fetch page 1 for inventory: .*returned HTTP 404",
            ),
        ],
    )
    def test_a_failed_sync_raises_and_leaves_no_connection(
        self,
        sample_catalog: p.Meltano.SingerCatalog,
        refused: str,
        error: type[Exception],
        message: str,
    ) -> None:
        """A refused discovery or page fails the sync, which closes its connections."""
        opened: list[str] = []
        closed: Queue[str] = Queue()
        with self._peer(opened, closed, refused=refused) as base_url:
            tap = self._tap(base_url, sample_catalog)
            with pytest.raises(error, match=message):
                tap.execute()

            self._all_closed(opened, closed)
            tm.that(tap.name, eq="flext-tap-oracle-wms")
