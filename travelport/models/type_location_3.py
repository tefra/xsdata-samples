from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.airport_3 import Airport3
from travelport.models.city_3 import City3
from travelport.models.city_or_airport_3 import CityOrAirport3

__NAMESPACE__ = "http://www.travelport.com/schema/common_v33_0"


@dataclass(kw_only=True)
class TypeLocation3:
    class Meta:
        name = "typeLocation"

    airport: Airport3 | None = field(
        default=None,
        metadata={
            "name": "Airport",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/common_v33_0",
        },
    )
    city: City3 | None = field(
        default=None,
        metadata={
            "name": "City",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/common_v33_0",
        },
    )
    city_or_airport: CityOrAirport3 | None = field(
        default=None,
        metadata={
            "name": "CityOrAirport",
            "type": "Element",
            "namespace": "http://www.travelport.com/schema/common_v33_0",
        },
    )
