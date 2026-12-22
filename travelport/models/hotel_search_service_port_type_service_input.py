from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.hotel_search_availability_req import (
    HotelSearchAvailabilityReq,
)

__NAMESPACE__ = "http://www.travelport.com/service/hotel_v52_0"


@dataclass(kw_only=True)
class HotelSearchServicePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: HotelSearchServicePortTypeServiceInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: HotelSearchServicePortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        hotel_search_availability_req: HotelSearchAvailabilityReq = field(
            metadata={
                "name": "HotelSearchAvailabilityReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/hotel_v52_0",
            }
        )

    @dataclass(kw_only=True)
    class Header:
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )
