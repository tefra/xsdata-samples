from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.rail_availability_search_req import (
    RailAvailabilitySearchReq,
)

__NAMESPACE__ = "http://www.travelport.com/service/rail_v52_0"


@dataclass(kw_only=True)
class RailAvailabilitySearchPortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: RailAvailabilitySearchPortTypeServiceInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: RailAvailabilitySearchPortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        rail_availability_search_req: RailAvailabilitySearchReq = field(
            metadata={
                "name": "RailAvailabilitySearchReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/rail_v52_0",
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
