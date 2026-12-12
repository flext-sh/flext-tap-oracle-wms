# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Tap Oracle Wms. Protocols package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_tap_oracle_wms._protocols.base import FlextTapOracleWmsProtocolsBase


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTapOracleWmsProtocolsBase": ".base",
}
__all__ = ("FlextTapOracleWmsProtocolsBase",)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
