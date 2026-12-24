from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_response import RegistryResponse

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


@dataclass(kw_only=True)
class RetrieveDocumentSetResponseType:
    registry_response: RegistryResponse = field(
        metadata={
            "name": "RegistryResponse",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0",
        }
    )
    document_response: list[
        RetrieveDocumentSetResponseType.DocumentResponse
    ] = field(
        default_factory=list,
        metadata={
            "name": "DocumentResponse",
            "type": "Element",
            "namespace": "urn:ihe:iti:xds-b:2007",
        },
    )

    @dataclass(kw_only=True)
    class DocumentResponse:
        """
        Parameters
        ----------
        home_community_id
            This corresponds to the home attribute of the Identifiable class
            in regrep RIM (regrep-rim-3.0-os.pdf, page 20)
        repository_unique_id
            This is the XDSDocumentEntry.repositoryUniqueId attribute in the
            XDS metadata
        document_unique_id
            This is the XDSDocumentEntry.uniqueId attribute in the XDS
            metadata
        new_repository_unique_id
            This identifies the Document Repository that will support
            retrieval of the document created as a result of retrieval of
            the On-Demand Document.  This is required when the On-Demand
            Document Source supports the Persistence of Retrieved Documents
            Option.
        new_document_unique_id
            This identifies the document returned in the response when
            retrieval is of an On-Demand Document.  This is required when
            retrieval is of an On-Demand Document.
        mime_type
        document
        """

        home_community_id: str | None = field(
            default=None,
            metadata={
                "name": "HomeCommunityId",
                "type": "Element",
                "namespace": "urn:ihe:iti:xds-b:2007",
                "max_length": 256,
            },
        )
        repository_unique_id: str = field(
            metadata={
                "name": "RepositoryUniqueId",
                "type": "Element",
                "namespace": "urn:ihe:iti:xds-b:2007",
                "max_length": 256,
            }
        )
        document_unique_id: str = field(
            metadata={
                "name": "DocumentUniqueId",
                "type": "Element",
                "namespace": "urn:ihe:iti:xds-b:2007",
                "max_length": 256,
            }
        )
        new_repository_unique_id: str | None = field(
            default=None,
            metadata={
                "name": "NewRepositoryUniqueId",
                "type": "Element",
                "namespace": "urn:ihe:iti:xds-b:2007",
                "max_length": 256,
            },
        )
        new_document_unique_id: str | None = field(
            default=None,
            metadata={
                "name": "NewDocumentUniqueId",
                "type": "Element",
                "namespace": "urn:ihe:iti:xds-b:2007",
                "max_length": 256,
            },
        )
        mime_type: str = field(
            metadata={
                "name": "mimeType",
                "type": "Element",
                "namespace": "urn:ihe:iti:xds-b:2007",
                "max_length": 256,
            }
        )
        document: bytes = field(
            metadata={
                "name": "Document",
                "type": "Element",
                "namespace": "urn:ihe:iti:xds-b:2007",
                "format": "base64",
            }
        )
