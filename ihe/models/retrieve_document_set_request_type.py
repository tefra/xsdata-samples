from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


@dataclass(kw_only=True)
class RetrieveDocumentSetRequestType:
    document_request: list[RetrieveDocumentSetRequestType.DocumentRequest] = (
        field(
            default_factory=list,
            metadata={
                "name": "DocumentRequest",
                "type": "Element",
                "namespace": "urn:ihe:iti:xds-b:2007",
                "min_occurs": 1,
            },
        )
    )

    @dataclass(kw_only=True)
    class DocumentRequest:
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
