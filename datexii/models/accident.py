from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.accident_cause_enum_2 import AccidentCauseEnum2
from datexii.models.accident_extension_type import AccidentExtensionType
from datexii.models.accident_type_enum_2 import AccidentTypeEnum2
from datexii.models.collision_type_enum_2 import CollisionTypeEnum2
from datexii.models.group_of_people_involved import GroupOfPeopleInvolved
from datexii.models.group_of_vehicles_involved import GroupOfVehiclesInvolved
from datexii.models.traffic_element import TrafficElement
from datexii.models.vehicle import Vehicle

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class Accident(TrafficElement):
    accident_cause: AccidentCauseEnum2 | None = field(
        default=None,
        metadata={
            "name": "accidentCause",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    accident_type: list[AccidentTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "accidentType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "min_occurs": 1,
        },
    )
    collision_type: CollisionTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "collisionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    total_number_of_people_involved: int | None = field(
        default=None,
        metadata={
            "name": "totalNumberOfPeopleInvolved",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    total_number_of_vehicles_involved: int | None = field(
        default=None,
        metadata={
            "name": "totalNumberOfVehiclesInvolved",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    vehicle_involved: list[Vehicle] = field(
        default_factory=list,
        metadata={
            "name": "vehicleInvolved",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    group_of_vehicles_involved: list[GroupOfVehiclesInvolved] = field(
        default_factory=list,
        metadata={
            "name": "groupOfVehiclesInvolved",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    group_of_people_involved: list[GroupOfPeopleInvolved] = field(
        default_factory=list,
        metadata={
            "name": "groupOfPeopleInvolved",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    accident_extension: AccidentExtensionType | None = field(
        default=None,
        metadata={
            "name": "_accidentExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
