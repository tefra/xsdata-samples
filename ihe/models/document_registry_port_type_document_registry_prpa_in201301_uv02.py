from __future__ import annotations

from ihe.models.document_registry_port_type_document_registry_prpa_in201301_uv02_input import (
    DocumentRegistryPortTypeDocumentRegistryPrpaIn201301Uv02Input,
)
from ihe.models.document_registry_port_type_document_registry_prpa_in201301_uv02_output import (
    DocumentRegistryPortTypeDocumentRegistryPrpaIn201301Uv02Output,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class DocumentRegistryPortTypeDocumentRegistryPrpaIn201301Uv02:
    style = "document"
    location = "http://servicelocation/DocumentRegistry_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:hl7-org:v3:PRPA_IN201301UV02"
    input = DocumentRegistryPortTypeDocumentRegistryPrpaIn201301Uv02Input
    output = DocumentRegistryPortTypeDocumentRegistryPrpaIn201301Uv02Output
