from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.non_vehicular_road_user_type_enum_4 import (
    NonVehicularRoadUserTypeEnum4,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/urbanExtensions"


@dataclass(kw_only=True)
class NonVehicularRoadUsers:
    non_vehicular_road_user: list[NonVehicularRoadUserTypeEnum4] = field(
        default_factory=list,
        metadata={
            "name": "nonVehicularRoadUser",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/urbanExtensions",
            "min_occurs": 1,
        },
    )
    non_vehicular_road_users_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_nonVehicularRoadUsersExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/urbanExtensions",
        },
    )
