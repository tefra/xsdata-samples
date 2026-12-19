from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.airport_6 import Airport6
from travelport.models.city_6 import City6
from travelport.models.city_or_airport_6 import CityOrAirport6
from travelport.models.coordinate_location_6 import CoordinateLocation6
from travelport.models.distance_6 import Distance6
from travelport.models.rail_location_6 import RailLocation6

__NAMESPACE__ = "http://www.travelport.com/schema/common_v38_0"


@dataclass(kw_only=True)
class TypeSearchLocation6:
    class Meta:
        name = "typeSearchLocation"

    airport: Airport6 | None = field(
        default=None,
        metadata={
            "name": "Airport",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/common_v38_0",
        },
    )
    city: City6 | None = field(
        default=None,
        metadata={
            "name": "City",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/common_v38_0",
        },
    )
    city_or_airport: CityOrAirport6 | None = field(
        default=None,
        metadata={
            "name": "CityOrAirport",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/common_v38_0",
        },
    )
    coordinate_location: CoordinateLocation6 | None = field(
        default=None,
        metadata={
            "name": "CoordinateLocation",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/common_v38_0",
        },
    )
    rail_location: RailLocation6 | None = field(
        default=None,
        metadata={
            "name": "RailLocation",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/common_v38_0",
        },
    )
    distance: Distance6 | None = field(
        default=None,
        metadata={
            "name": "Distance",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/common_v38_0",
        },
    )
