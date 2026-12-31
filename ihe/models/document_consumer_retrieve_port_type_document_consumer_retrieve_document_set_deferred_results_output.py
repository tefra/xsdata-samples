from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from ihe.models.registry_response import RegistryResponse

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


@dataclass(kw_only=True)
class DocumentConsumerRetrievePortTypeDocumentConsumerRetrieveDocumentSetDeferredResultsOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: (
        DocumentConsumerRetrievePortTypeDocumentConsumerRetrieveDocumentSetDeferredResultsOutput.Header
        | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: DocumentConsumerRetrievePortTypeDocumentConsumerRetrieveDocumentSetDeferredResultsOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        registry_response: RegistryResponse | None = field(
            default=None,
            metadata={
                "name": "RegistryResponse",
                "type": "Element",
                "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0",
            },
        )
        fault: (
            DocumentConsumerRetrievePortTypeDocumentConsumerRetrieveDocumentSetDeferredResultsOutput.Body.Fault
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
            code: DocumentConsumerRetrievePortTypeDocumentConsumerRetrieveDocumentSetDeferredResultsOutput.Body.Fault.Code = field(
                metadata={
                    "name": "Code",
                    "type": "Element",
                }
            )
            reason: DocumentConsumerRetrievePortTypeDocumentConsumerRetrieveDocumentSetDeferredResultsOutput.Body.Fault.Reason = field(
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
                    DocumentConsumerRetrievePortTypeDocumentConsumerRetrieveDocumentSetDeferredResultsOutput.Body.Fault.Code.Subcode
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
