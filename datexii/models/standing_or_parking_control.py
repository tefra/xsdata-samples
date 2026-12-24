from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from datexii.models.extension_type import ExtensionType
from datexii.models.standing_or_parking_control_type_enum_2 import (
    StandingOrParkingControlTypeEnum2,
)
from datexii.models.type_of_regulation import TypeOfRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class StandingOrParkingControl(TypeOfRegulation):
    standing_or_parking_control_type: StandingOrParkingControlTypeEnum2 = (
        field(
            metadata={
                "name": "standingOrParkingControlType",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            }
        )
    )
    permitted_standing_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "permittedStandingTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    permitted_parking_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "permittedParkingTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    paid_parking: bool | None = field(
        default=None,
        metadata={
            "name": "paidParking",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    standing_or_parking_control_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_standingOrParkingControlExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
