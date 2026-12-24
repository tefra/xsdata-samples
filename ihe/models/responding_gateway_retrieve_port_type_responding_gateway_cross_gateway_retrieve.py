from __future__ import annotations

from ihe.models.responding_gateway_retrieve_port_type_responding_gateway_cross_gateway_retrieve_input import (
    RespondingGatewayRetrievePortTypeRespondingGatewayCrossGatewayRetrieveInput,
)
from ihe.models.responding_gateway_retrieve_port_type_responding_gateway_cross_gateway_retrieve_output import (
    RespondingGatewayRetrievePortTypeRespondingGatewayCrossGatewayRetrieveOutput,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class RespondingGatewayRetrievePortTypeRespondingGatewayCrossGatewayRetrieve:
    style = "document"
    location = "http://servicelocation/RespondingGatewayRetrieve_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:ihe:iti:2007:CrossGatewayRetrieve"
    input = RespondingGatewayRetrievePortTypeRespondingGatewayCrossGatewayRetrieveInput
    output = RespondingGatewayRetrievePortTypeRespondingGatewayCrossGatewayRetrieveOutput
