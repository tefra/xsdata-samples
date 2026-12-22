from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.branded_fare_search_req import BrandedFareSearchReq

__NAMESPACE__ = "http://www.travelport.com/service/util_v52_0"


@dataclass(kw_only=True)
class BrandedFareSearchPortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: BrandedFareSearchPortTypeServiceInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: BrandedFareSearchPortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        branded_fare_search_req: BrandedFareSearchReq = field(
            metadata={
                "name": "BrandedFareSearchReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/util_v52_0",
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
