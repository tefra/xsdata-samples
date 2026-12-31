from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from ihe.models.prpa_in201306_uv02 import PrpaIn201306Uv02

__NAMESPACE__ = "urn:ihe:iti:xcpd:2009"


@dataclass(kw_only=True)
class RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Output:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: (
        RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Output.Header
        | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Output.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        prpa_in201306_uv02: PrpaIn201306Uv02 | None = field(
            default=None,
            metadata={
                "name": "PRPA_IN201306UV02",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
            },
        )
        fault: (
            RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Output.Body.Fault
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
            code: RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Output.Body.Fault.Code = field(
                metadata={
                    "name": "Code",
                    "type": "Element",
                }
            )
            reason: RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Output.Body.Fault.Reason = field(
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
                    RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Output.Body.Fault.Code.Subcode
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
