from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_reference import FacilityObjectReference
from datexii.models.occupancy_level import OccupancyLevel

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class DemandSpaceType:
    space_id: list[FacilityObjectReference] = field(
        default_factory=list,
        metadata={
            "name": "spaceId",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    actual_start: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "actualStart",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    actual_end: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "actualEnd",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    detection_update_time: XmlDateTime = field(
        metadata={
            "name": "detectionUpdateTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    estimated_start: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "estimatedStart",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    estimated_end: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "estimatedEnd",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    occupancy_level: OccupancyLevel | None = field(
        default=None,
        metadata={
            "name": "occupancyLevel",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    demand_space_type_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_demandSpaceTypeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
