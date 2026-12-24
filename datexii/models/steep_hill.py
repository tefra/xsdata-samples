from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.steep_hill_direction_type_enum_2 import (
    SteepHillDirectionTypeEnum2,
)
from datexii.models.warning import Warning

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class SteepHill(Warning):
    road_gradient_value: float = field(
        metadata={
            "name": "roadGradientValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    steep_hill_direction_type: SteepHillDirectionTypeEnum2 = field(
        metadata={
            "name": "steepHillDirectionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    steep_hill_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_steepHillExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
