from __future__ import annotations

from ihe.models.responding_gateway_port_type_responding_gateway_prpa_in201305_uv02_input import (
    RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Input,
)
from ihe.models.responding_gateway_port_type_responding_gateway_prpa_in201305_uv02_output import (
    RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Output,
)

__NAMESPACE__ = "urn:ihe:iti:xcpd:2009"


class RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02:
    style = "document"
    location = "https://example.org/RespondingGateway_Soap12"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action_required = "false"
    input = RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Input
    output = RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Output
