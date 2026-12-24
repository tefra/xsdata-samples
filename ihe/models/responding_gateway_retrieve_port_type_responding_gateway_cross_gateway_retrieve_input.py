from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.retrieve_document_set_request import RetrieveDocumentSetRequest

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


@dataclass(kw_only=True)
class RespondingGatewayRetrievePortTypeRespondingGatewayCrossGatewayRetrieveInput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: (
        RespondingGatewayRetrievePortTypeRespondingGatewayCrossGatewayRetrieveInput.Header
        | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: RespondingGatewayRetrievePortTypeRespondingGatewayCrossGatewayRetrieveInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        retrieve_document_set_request: RetrieveDocumentSetRequest = field(
            metadata={
                "name": "RetrieveDocumentSetRequest",
                "type": "Element",
                "namespace": "urn:ihe:iti:xds-b:2007",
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
