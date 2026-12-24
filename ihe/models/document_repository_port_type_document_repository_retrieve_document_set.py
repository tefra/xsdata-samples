from __future__ import annotations

from ihe.models.document_repository_port_type_document_repository_retrieve_document_set_input import (
    DocumentRepositoryPortTypeDocumentRepositoryRetrieveDocumentSetInput,
)
from ihe.models.document_repository_port_type_document_repository_retrieve_document_set_output import (
    DocumentRepositoryPortTypeDocumentRepositoryRetrieveDocumentSetOutput,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class DocumentRepositoryPortTypeDocumentRepositoryRetrieveDocumentSet:
    style = "document"
    location = "http://servicelocation/DocumentRepository_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:ihe:iti:2007:RetrieveDocumentSet"
    input = (
        DocumentRepositoryPortTypeDocumentRepositoryRetrieveDocumentSetInput
    )
    output = (
        DocumentRepositoryPortTypeDocumentRepositoryRetrieveDocumentSetOutput
    )
