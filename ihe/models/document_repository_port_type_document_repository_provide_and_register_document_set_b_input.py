from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.provide_and_register_document_set_request import (
    ProvideAndRegisterDocumentSetRequest,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


@dataclass(kw_only=True)
class DocumentRepositoryPortTypeDocumentRepositoryProvideAndRegisterDocumentSetBInput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: (
        DocumentRepositoryPortTypeDocumentRepositoryProvideAndRegisterDocumentSetBInput.Header
        | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: DocumentRepositoryPortTypeDocumentRepositoryProvideAndRegisterDocumentSetBInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        provide_and_register_document_set_request: ProvideAndRegisterDocumentSetRequest = field(
            metadata={
                "name": "ProvideAndRegisterDocumentSetRequest",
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
