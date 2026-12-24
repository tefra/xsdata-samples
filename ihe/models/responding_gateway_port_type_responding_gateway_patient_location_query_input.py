from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.patient_location_query_request import (
    PatientLocationQueryRequest,
)

__NAMESPACE__ = "urn:ihe:iti:xcpd:2009"


@dataclass(kw_only=True)
class RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryInput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: (
        RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryInput.Header
        | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        patient_location_query_request: PatientLocationQueryRequest = field(
            metadata={
                "name": "PatientLocationQueryRequest",
                "type": "Element",
                "namespace": "urn:ihe:iti:xcpd:2009",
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
