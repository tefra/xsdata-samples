from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.parking_status_information import ParkingStatusInformation

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class SpaceStatus(ParkingStatusInformation):
    occupied: bool = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    declaration_valid_now: bool | None = field(
        default=None,
        metadata={
            "name": "declarationValidNow",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    measurement_or_calculation_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "measurementOrCalculationTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    last_calibration: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastCalibration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    space_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_spaceStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
