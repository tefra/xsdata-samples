from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.road_sign import RoadSign
from datexii.models.warning import Warning

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class WarningWithoutRegulation:
    type_of_warning_without_regulation: list[Warning] = field(
        default_factory=list,
        metadata={
            "name": "typeOfWarningWithoutRegulation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "min_occurs": 1,
        },
    )
    condition: Condition1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    road_sign: list[RoadSign] = field(
        default_factory=list,
        metadata={
            "name": "roadSign",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    warning_without_regulation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_warningWithoutRegulationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
