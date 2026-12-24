from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.submit_objects_request import SubmitObjectsRequest

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


@dataclass(kw_only=True)
class ProvideAndRegisterDocumentSetRequestType:
    submit_objects_request: SubmitObjectsRequest = field(
        metadata={
            "name": "SubmitObjectsRequest",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:lcm:3.0",
        }
    )
    document: list[ProvideAndRegisterDocumentSetRequestType.Document] = field(
        default_factory=list,
        metadata={
            "name": "Document",
            "type": "Element",
            "namespace": "urn:ihe:iti:xds-b:2007",
        },
    )

    @dataclass(kw_only=True)
    class Document:
        """
        Parameters
        ----------
        value
        id
            This corresponds to the ExtrinsicObject id in the eb RIM
            metadata a provides a linkage between the actual document data
            and its metadata
        """

        value: bytes = field(
            metadata={
                "format": "base64",
            }
        )
        id: str = field(
            metadata={
                "type": "Attribute",
            }
        )
