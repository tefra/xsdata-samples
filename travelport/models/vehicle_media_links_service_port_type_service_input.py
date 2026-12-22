from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.vehicle_media_links_req import VehicleMediaLinksReq

__NAMESPACE__ = "http://www.travelport.com/service/vehicle_v52_0"


@dataclass(kw_only=True)
class VehicleMediaLinksServicePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: VehicleMediaLinksServicePortTypeServiceInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: VehicleMediaLinksServicePortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        vehicle_media_links_req: VehicleMediaLinksReq = field(
            metadata={
                "name": "VehicleMediaLinksReq",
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
