from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.vehicle_search_availability_req import (
    VehicleSearchAvailabilityReq,
)

__NAMESPACE__ = "http://www.travelport.com/service/vehicle_v52_0"


@dataclass(kw_only=True)
class VehicleSearchServicePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: VehicleSearchServicePortTypeServiceInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: VehicleSearchServicePortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        vehicle_search_availability_req: VehicleSearchAvailabilityReq = field(
            metadata={
                "name": "VehicleSearchAvailabilityReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/vehicle_v52_0",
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
