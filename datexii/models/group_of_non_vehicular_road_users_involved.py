from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.injury_status_type_enum_2 import InjuryStatusTypeEnum2
from datexii.models.non_vehicular_road_users import NonVehicularRoadUsers

__NAMESPACE__ = "http://datex2.eu/schema/3/urbanExtensions"


@dataclass(kw_only=True)
class GroupOfNonVehicularRoadUsersInvolved:
    number_of_non_vehicular_road_users: int | None = field(
        default=None,
        metadata={
            "name": "numberOfNonVehicularRoadUsers",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/urbanExtensions",
        },
    )
    injury_status_type: InjuryStatusTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "injuryStatusType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/urbanExtensions",
        },
    )
    non_vehicular_road_users: NonVehicularRoadUsers | None = field(
        default=None,
        metadata={
            "name": "nonVehicularRoadUsers",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/urbanExtensions",
        },
    )
    group_of_non_vehicular_road_users_involved_extension: (
        ExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_groupOfNonVehicularRoadUsersInvolvedExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/urbanExtensions",
        },
    )
