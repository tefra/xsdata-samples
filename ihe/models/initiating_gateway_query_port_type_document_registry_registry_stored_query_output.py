from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from ihe.models.adhoc_query_response import AdhocQueryResponse

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


@dataclass(kw_only=True)
class InitiatingGatewayQueryPortTypeDocumentRegistryRegistryStoredQueryOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: (
        InitiatingGatewayQueryPortTypeDocumentRegistryRegistryStoredQueryOutput.Header
        | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: InitiatingGatewayQueryPortTypeDocumentRegistryRegistryStoredQueryOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        adhoc_query_response: AdhocQueryResponse | None = field(
            default=None,
            metadata={
                "name": "AdhocQueryResponse",
                "type": "Element",
                "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
            },
        )
        fault: (
            InitiatingGatewayQueryPortTypeDocumentRegistryRegistryStoredQueryOutput.Body.Fault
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
            code: InitiatingGatewayQueryPortTypeDocumentRegistryRegistryStoredQueryOutput.Body.Fault.Code = field(
                metadata={
                    "name": "Code",
                    "type": "Element",
                }
            )
            reason: InitiatingGatewayQueryPortTypeDocumentRegistryRegistryStoredQueryOutput.Body.Fault.Reason = field(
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
                    InitiatingGatewayQueryPortTypeDocumentRegistryRegistryStoredQueryOutput.Body.Fault.Code.Subcode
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
