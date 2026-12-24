from __future__ import annotations

from ihe.models.document_registry_port_type_document_registry_registry_stored_query_input import (
    DocumentRegistryPortTypeDocumentRegistryRegistryStoredQueryInput,
)
from ihe.models.document_registry_port_type_document_registry_registry_stored_query_output import (
    DocumentRegistryPortTypeDocumentRegistryRegistryStoredQueryOutput,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class DocumentRegistryPortTypeDocumentRegistryRegistryStoredQuery:
    style = "document"
    location = "http://servicelocation/DocumentRegistry_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:ihe:iti:2007:RegistryStoredQuery"
    input = DocumentRegistryPortTypeDocumentRegistryRegistryStoredQueryInput
    output = DocumentRegistryPortTypeDocumentRegistryRegistryStoredQueryOutput
