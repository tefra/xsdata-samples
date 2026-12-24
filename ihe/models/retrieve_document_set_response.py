from __future__ import annotations

from dataclasses import dataclass

from ihe.models.retrieve_document_set_response_type import (
    RetrieveDocumentSetResponseType,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


@dataclass(kw_only=True)
class RetrieveDocumentSetResponse(RetrieveDocumentSetResponseType):
    class Meta:
        namespace = "urn:ihe:iti:xds-b:2007"
