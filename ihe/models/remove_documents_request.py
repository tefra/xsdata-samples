from __future__ import annotations

from dataclasses import dataclass

from ihe.models.retrieve_document_set_request_type import (
    RetrieveDocumentSetRequestType,
)

__NAMESPACE__ = "urn:ihe:iti:rmd:2017"


@dataclass(kw_only=True)
class RemoveDocumentsRequest(RetrieveDocumentSetRequestType):
    class Meta:
        namespace = "urn:ihe:iti:rmd:2017"
