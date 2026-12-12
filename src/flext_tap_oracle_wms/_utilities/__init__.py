# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Tap Oracle Wms. Utilities package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_tap_oracle_wms._utilities.mapping import (
        FlextTapOracleWmsUtilitiesConversion,
    )


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTapOracleWmsUtilitiesConversion": ".mapping",
}
__all__ = ("FlextTapOracleWmsUtilitiesConversion",)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
