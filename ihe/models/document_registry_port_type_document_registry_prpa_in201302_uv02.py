from __future__ import annotations

from ihe.models.document_registry_port_type_document_registry_prpa_in201302_uv02_input import (
    DocumentRegistryPortTypeDocumentRegistryPrpaIn201302Uv02Input,
)
from ihe.models.document_registry_port_type_document_registry_prpa_in201302_uv02_output import (
    DocumentRegistryPortTypeDocumentRegistryPrpaIn201302Uv02Output,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class DocumentRegistryPortTypeDocumentRegistryPrpaIn201302Uv02:
    style = "document"
    location = "http://servicelocation/DocumentRegistry_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:hl7-org:v3:PRPA_IN201302UV02"
    input = DocumentRegistryPortTypeDocumentRegistryPrpaIn201302Uv02Input
    output = DocumentRegistryPortTypeDocumentRegistryPrpaIn201302Uv02Output
