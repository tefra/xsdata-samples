from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from ihe.models.patient_location_query_response import (
    PatientLocationQueryResponse,
)

__NAMESPACE__ = "urn:ihe:iti:xcpd:2009"


@dataclass(kw_only=True)
class RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: (
        RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryOutput.Header
        | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        patient_location_query_response: (
            PatientLocationQueryResponse | None
        ) = field(
            default=None,
            metadata={
                "name": "PatientLocationQueryResponse",
                "type": "Element",
                "namespace": "urn:ihe:iti:xcpd:2009",
            },
        )
        fault: (
            RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryOutput.Body.Fault
            | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            code: RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryOutput.Body.Fault.Code = field(
                metadata={
                    "name": "Code",
                    "type": "Element",
                }
            )
            reason: RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryOutput.Body.Fault.Reason = field(
                metadata={
                    "name": "Reason",
                    "type": "Element",
                }
            )
            node: str | None = field(
                default=None,
                metadata={
                    "name": "Node",
                    "type": "Element",
                },
            )
            role: str | None = field(
                default=None,
                metadata={
                    "name": "Role",
                    "type": "Element",
                },
            )
            detail: object | None = field(
                default=None,
                metadata={
                    "name": "Detail",
                    "type": "Element",
                },
            )

            @dataclass(kw_only=True)
            class Code:
                value: QName = field(
                    metadata={
                        "name": "Value",
                        "type": "Element",
                    }
                )
                subcode: (
                    RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryOutput.Body.Fault.Code.Subcode
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "Subcode",
                        "type": "Element",
                    },
                )

                @dataclass(kw_only=True)
                class Subcode:
                    value: QName = field(
                        metadata={
                            "name": "Value",
                            "type": "Element",
                        }
                    )

            @dataclass(kw_only=True)
            class Reason:
                text: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "Text",
                        "type": "Element",
                    },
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
