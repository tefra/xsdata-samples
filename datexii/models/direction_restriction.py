from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.direction_restriction_type_enum_2 import (
    DirectionRestrictionTypeEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.type_of_regulation import TypeOfRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class DirectionRestriction(TypeOfRegulation):
    direction_to_be_followed: DirectionRestrictionTypeEnum2 = field(
        metadata={
            "name": "directionToBeFollowed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    respect_bicycle: bool | None = field(
        default=None,
        metadata={
            "name": "respectBicycle",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    respect_pedestrian: bool | None = field(
        default=None,
        metadata={
            "name": "respectPedestrian",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    respect_motorised_personal_transport_devices: bool | None = field(
        default=None,
        metadata={
            "name": "respectMotorisedPersonalTransportDevices",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    direction_restriction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_directionRestrictionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
