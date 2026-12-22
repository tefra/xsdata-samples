from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.hotel_super_shopper_req import HotelSuperShopperReq

__NAMESPACE__ = "http://www.travelport.com/service/hotel_v52_0"


@dataclass(kw_only=True)
class HotelSuperShopperServicePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: HotelSuperShopperServicePortTypeServiceInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: HotelSuperShopperServicePortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        hotel_super_shopper_req: HotelSuperShopperReq = field(
            metadata={
                "name": "HotelSuperShopperReq",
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
