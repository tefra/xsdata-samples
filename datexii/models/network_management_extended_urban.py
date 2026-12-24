from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.non_vehicular_road_users import NonVehicularRoadUsers

__NAMESPACE__ = "http://datex2.eu/schema/3/urbanExtensions"


@dataclass(kw_only=True)
class NetworkManagementExtendedUrban:
    for_non_motorised_road_users: NonVehicularRoadUsers | None = field(
        default=None,
        metadata={
            "name": "forNonMotorisedRoadUsers",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/urbanExtensions",
        },
    )
