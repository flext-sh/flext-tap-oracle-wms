"""FlextTapOracleWmsConfig — frozen config singleton for flext-tap-oracle-wms.

See ADR-005 §7.

Model-less: business rules live in ``config/*.yaml`` under the ``TapOracleWms:`` key and
are exposed through the open ``config.TapOracleWms`` namespace (``extra="allow"``), with
no per-domain model. Access is ``config.TapOracleWms.<domain>[<key>...]``.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import Annotated, Self

from flext_core import t
from flext_meltano import FlextMeltanoConfig, m


class FlextTapOracleWmsConfig(FlextMeltanoConfig):
    """TapOracleWms config auto-loaded model-less from ``config/*.yaml``.

    MRO carries ``FlextSettings`` FIRST (ENFORCE-042); the class stays a frozen,
    YAML-validated config singleton.
    """

    # ENFORCE-042 namespace-holder contract: ``FlextSettings`` contributes
    # namespacing only — instance machinery stays plain object semantics so the
    # settings singleton ``__new__`` cannot leak into the config singleton.
    # The inherited pydantic ``__init__`` still runs the frozen, YAML-validated
    # construction, and the inherited pydantic ``__setattr__`` keeps the frozen
    # guard.
    def __new__(cls, *args: t.JsonValue, **kwargs: t.JsonValue) -> Self:
        _ = args, kwargs
        return object.__new__(cls)

    # Identity equality/hash per the frozen-config singleton contract: plain
    # object semantics, never the inherited pydantic field comparison. The
    # ``object`` annotation is the narrowest spelling pyright's LSP override
    # contract admits, mirroring ``FlextMeltanoConstantsSettings``; the
    # ``ban-broad-annotation`` dunder carve-out does not reach typed parameters,
    # so the directive below is a scoped admission of that tooling conflict.
    def __eq__(self, other: object) -> bool:
        """Identity equality per the frozen-config singleton contract.

        Returns:
            The resulting ``bool``.

        """
        return object.__eq__(self, other)

    def __hash__(self) -> int:
        """Identity hash per the frozen-config singleton contract.

        Returns:
            The resulting ``int``.

        """
        return object.__hash__(self)

    TapOracleWms: Annotated[
        m.Meltano.MeltanoNamespace,
        m.Field(
            description=(
                "Open namespace exposing ``config/*.yaml`` under ``TapOracleWms``."
            ),
        ),
    ] = m.Meltano.MeltanoNamespace()


config: FlextTapOracleWmsConfig
"""The process-wide frozen config singleton; resolved on first read."""


def __getattr__(name: str) -> FlextTapOracleWmsConfig:
    """Resolve the config singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "config":
        return FlextTapOracleWmsConfig.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextTapOracleWmsConfig", "config"]
