from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.group_of_non_vehicular_road_users_involved import (
    GroupOfNonVehicularRoadUsersInvolved,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/urbanExtensions"


@dataclass(kw_only=True)
class AccidentExtendedUrban:
    group_of_non_vehicular_road_users_involved: list[
        GroupOfNonVehicularRoadUsersInvolved
    ] = field(
        default_factory=list,
        metadata={
            "name": "groupOfNonVehicularRoadUsersInvolved",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/urbanExtensions",
        },
    )
