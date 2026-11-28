# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Tap Oracle Wms. Typings package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_tap_oracle_wms._typings.base import FlextTapOracleWmsTypingsBase


__all__: tuple[str, ...] = ("FlextTapOracleWmsTypingsBase",)

install_lazy_exports(
    __name__,
    globals(),
    {"FlextTapOracleWmsTypingsBase": ".base"},
    public_exports=__all__,
    deferred_members=("FlextTapOracleWmsTypingsBase",),
)
