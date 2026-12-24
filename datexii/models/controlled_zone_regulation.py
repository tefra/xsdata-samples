from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.enforcement_method_type_enum_2 import (
    EnforcementMethodTypeEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.penalty import Penalty
from datexii.models.traffic_regulation import TrafficRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class ControlledZoneRegulation(TrafficRegulation):
    enforcement_method_type: list[EnforcementMethodTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "enforcementMethodType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    penalty: list[Penalty] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    controlled_zone_regulation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_controlledZoneRegulationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
