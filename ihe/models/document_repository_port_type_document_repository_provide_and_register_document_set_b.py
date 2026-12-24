from __future__ import annotations

from ihe.models.document_repository_port_type_document_repository_provide_and_register_document_set_b_input import (
    DocumentRepositoryPortTypeDocumentRepositoryProvideAndRegisterDocumentSetBInput,
)
from ihe.models.document_repository_port_type_document_repository_provide_and_register_document_set_b_output import (
    DocumentRepositoryPortTypeDocumentRepositoryProvideAndRegisterDocumentSetBOutput,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class DocumentRepositoryPortTypeDocumentRepositoryProvideAndRegisterDocumentSetB:
    style = "document"
    location = "http://servicelocation/DocumentRepository_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:ihe:iti:2007:ProvideAndRegisterDocumentSet-b"
    input = DocumentRepositoryPortTypeDocumentRepositoryProvideAndRegisterDocumentSetBInput
    output = DocumentRepositoryPortTypeDocumentRepositoryProvideAndRegisterDocumentSetBOutput
