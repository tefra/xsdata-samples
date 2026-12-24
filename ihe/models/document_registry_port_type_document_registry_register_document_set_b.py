from __future__ import annotations

from ihe.models.document_registry_port_type_document_registry_register_document_set_b_input import (
    DocumentRegistryPortTypeDocumentRegistryRegisterDocumentSetBInput,
)
from ihe.models.document_registry_port_type_document_registry_register_document_set_b_output import (
    DocumentRegistryPortTypeDocumentRegistryRegisterDocumentSetBOutput,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class DocumentRegistryPortTypeDocumentRegistryRegisterDocumentSetB:
    style = "document"
    location = "http://servicelocation/DocumentRegistry_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:ihe:iti:2007:RegisterDocumentSet-b"
    input = DocumentRegistryPortTypeDocumentRegistryRegisterDocumentSetBInput
    output = DocumentRegistryPortTypeDocumentRegistryRegisterDocumentSetBOutput
