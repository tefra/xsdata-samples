from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.submit_objects_request import SubmitObjectsRequest

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


@dataclass(kw_only=True)
class UpdateResponderBindingSoap12UpdateResponderRestrictedUpdateDocumentSetInput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: (
        UpdateResponderBindingSoap12UpdateResponderRestrictedUpdateDocumentSetInput.Header
        | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: UpdateResponderBindingSoap12UpdateResponderRestrictedUpdateDocumentSetInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        submit_objects_request: SubmitObjectsRequest = field(
            metadata={
                "name": "SubmitObjectsRequest",
                "type": "Element",
                "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:lcm:3.0",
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
