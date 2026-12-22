from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.reference_data_retrieve_req import (
    ReferenceDataRetrieveReq,
)

__NAMESPACE__ = "http://www.travelport.com/service/util_v52_0"


@dataclass(kw_only=True)
class ReferenceDataRetrievePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: ReferenceDataRetrievePortTypeServiceInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: ReferenceDataRetrievePortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        reference_data_retrieve_req: ReferenceDataRetrieveReq = field(
            metadata={
                "name": "ReferenceDataRetrieveReq",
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
