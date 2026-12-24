from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.traffic_regulation_installer_type_enum_1 import (
    TrafficRegulationInstallerTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TrafficRegulationInstallerTypeEnum2:
    class Meta:
        name = "_TrafficRegulationInstallerTypeEnum"

    value: TrafficRegulationInstallerTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
