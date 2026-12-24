from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.adhoc_query_response import AdhocQueryResponse

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


@dataclass(kw_only=True)
class DocumentConsumerQueryPortTypeDocumentConsumerRegistryStoredQueryDeferredResultsInput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: (
        DocumentConsumerQueryPortTypeDocumentConsumerRegistryStoredQueryDeferredResultsInput.Header
        | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: DocumentConsumerQueryPortTypeDocumentConsumerRegistryStoredQueryDeferredResultsInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        adhoc_query_response: AdhocQueryResponse = field(
            metadata={
                "name": "AdhocQueryResponse",
                "type": "Element",
                "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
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
