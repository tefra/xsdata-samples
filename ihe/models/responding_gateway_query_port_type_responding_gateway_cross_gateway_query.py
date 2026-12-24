from __future__ import annotations

from ihe.models.responding_gateway_query_port_type_responding_gateway_cross_gateway_query_input import (
    RespondingGatewayQueryPortTypeRespondingGatewayCrossGatewayQueryInput,
)
from ihe.models.responding_gateway_query_port_type_responding_gateway_cross_gateway_query_output import (
    RespondingGatewayQueryPortTypeRespondingGatewayCrossGatewayQueryOutput,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class RespondingGatewayQueryPortTypeRespondingGatewayCrossGatewayQuery:
    style = "document"
    location = "http://servicelocation/RespondingGatewayQuery_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:ihe:iti:2007:CrossGatewayQuery"
    input = (
        RespondingGatewayQueryPortTypeRespondingGatewayCrossGatewayQueryInput
    )
    output = (
        RespondingGatewayQueryPortTypeRespondingGatewayCrossGatewayQueryOutput
    )
