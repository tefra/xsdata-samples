from __future__ import annotations

from ihe.models.initiating_gateway_retrieve_port_type_document_repository_retrieve_document_set_input import (
    InitiatingGatewayRetrievePortTypeDocumentRepositoryRetrieveDocumentSetInput,
)
from ihe.models.initiating_gateway_retrieve_port_type_document_repository_retrieve_document_set_output import (
    InitiatingGatewayRetrievePortTypeDocumentRepositoryRetrieveDocumentSetOutput,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class InitiatingGatewayRetrievePortTypeDocumentRepositoryRetrieveDocumentSet:
    style = "document"
    location = "http://servicelocation/InitiatingGatewayRetrieve_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:ihe:iti:2007:RetrieveDocumentSet"
    input = InitiatingGatewayRetrievePortTypeDocumentRepositoryRetrieveDocumentSetInput
    output = InitiatingGatewayRetrievePortTypeDocumentRepositoryRetrieveDocumentSetOutput
