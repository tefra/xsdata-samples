from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.junction_information import JunctionInformation
from datexii.models.point_location import PointLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class PointLocationForParking(PointLocation):
    junction_information: JunctionInformation | None = field(
        default=None,
        metadata={
            "name": "junctionInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    point_location_for_parking_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pointLocationForParkingExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
