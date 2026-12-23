"""FLEXT service orchestrator for tap-oracle-wms.

Thin facade — all infrastructure from ``FlextMeltanoTapServiceBase`` via MRO.
Only domain-specific tap creation defined here.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import Annotated, override

from flext_meltano import FlextMeltanoSingerTapAdapter, FlextMeltanoTapServiceBase
from flext_meltano.services import FlextMeltanoDeclarativeTap

from flext_tap_oracle_wms import FlextTapOracleWms, m, p, t, u


class FlextTapOracleWmsService(FlextMeltanoTapServiceBase):
    """Orchestrator for tap-oracle-wms. All behavior from base via MRO."""

    tap_name: Annotated[
        t.NonEmptyStr,
        m.Field(description="Canonical Singer tap identifier."),
    ] = "tap-oracle-wms"

    @override
    def create_tap_instance(
        self,
        settings: p.Settings | t.JsonMapping | None = None,
    ) -> p.Meltano.SingerTapInstance:
        """Create the internal tap runtime backed by Singer SDK.

        With no explicit settings, the class-based Singer command parses its
        options before constructing the tap. Metadata commands need no WMS
        configuration or discovery.

        Args:
            settings: Settings mapping or model to seed the tap config, or None
                to defer to the Singer CLI ``--config`` parsing.

        Returns:
            The resulting ``p.Meltano.SingerTapInstance``.

        """
        if settings is None:
            return FlextMeltanoDeclarativeTap.Instance(FlextTapOracleWms)
        raw_config = u.json_dict_adapter().validate_python(
            settings.model_dump() if isinstance(settings, p.HasModelDump) else settings,
        )
        return FlextMeltanoSingerTapAdapter(
            FlextTapOracleWms(config=raw_config, validate_config=False),
        )


tap_oracle_wms: FlextTapOracleWmsService
"""The process-wide tap_oracle_wms facade singleton; resolved on first read."""


def __getattr__(name: str) -> FlextTapOracleWmsService:
    """Resolve the tap_oracle_wms singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "tap_oracle_wms":
        return FlextTapOracleWmsService.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextTapOracleWmsService", "tap_oracle_wms"]
