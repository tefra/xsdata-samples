from __future__ import annotations

from dataclasses import dataclass

from ihe.models.provide_and_register_document_set_request_type import (
    ProvideAndRegisterDocumentSetRequestType,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


@dataclass(kw_only=True)
class ProvideAndRegisterDocumentSetRequest(
    ProvideAndRegisterDocumentSetRequestType
):
    class Meta:
        namespace = "urn:ihe:iti:xds-b:2007"
