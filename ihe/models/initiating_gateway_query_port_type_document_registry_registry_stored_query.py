from __future__ import annotations

from ihe.models.initiating_gateway_query_port_type_document_registry_registry_stored_query_input import (
    InitiatingGatewayQueryPortTypeDocumentRegistryRegistryStoredQueryInput,
)
from ihe.models.initiating_gateway_query_port_type_document_registry_registry_stored_query_output import (
    InitiatingGatewayQueryPortTypeDocumentRegistryRegistryStoredQueryOutput,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class InitiatingGatewayQueryPortTypeDocumentRegistryRegistryStoredQuery:
    style = "document"
    location = "http://servicelocation/InitiatingGatewayQuery_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:ihe:iti:2007:RegistryStoredQuery"
    input = (
        InitiatingGatewayQueryPortTypeDocumentRegistryRegistryStoredQueryInput
    )
    output = (
        InitiatingGatewayQueryPortTypeDocumentRegistryRegistryStoredQueryOutput
    )
