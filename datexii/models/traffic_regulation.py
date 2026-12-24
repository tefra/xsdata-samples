from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activation_status_enum_2 import ActivationStatusEnum2
from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.permit_information import PermitInformation
from datexii.models.road_sign import RoadSign
from datexii.models.type_of_regulation import TypeOfRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TrafficRegulation:
    status: ActivationStatusEnum2 | None = field(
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
    type_of_regulation: list[TypeOfRegulation] = field(
        default_factory=list,
        metadata={
            "name": "typeOfRegulation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    condition: Condition1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    permit_information: list[PermitInformation] = field(
        default_factory=list,
        metadata={
            "name": "permitInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    traffic_regulation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficRegulationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
