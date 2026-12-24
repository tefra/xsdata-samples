from __future__ import annotations

from dataclasses import dataclass

from ihe.models.retrieve_document_set_request_type import (
    RetrieveDocumentSetRequestType,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


@dataclass(kw_only=True)
class RetrieveDocumentSetRequest(RetrieveDocumentSetRequestType):
    class Meta:
        namespace = "urn:ihe:iti:xds-b:2007"
