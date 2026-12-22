from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.external_cache_access_req import ExternalCacheAccessReq

__NAMESPACE__ = "http://www.travelport.com/service/system_v32_0"


@dataclass(kw_only=True)
class ExternalCacheAccessPortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: ExternalCacheAccessPortTypeServiceInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: ExternalCacheAccessPortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        external_cache_access_req: ExternalCacheAccessReq = field(
            metadata={
                "name": "ExternalCacheAccessReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/system_v32_0",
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
