from __future__ import annotations

from ihe.models.responding_gateway_port_type_responding_gateway_patient_location_query_input import (
    RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryInput,
)
from ihe.models.responding_gateway_port_type_responding_gateway_patient_location_query_output import (
    RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryOutput,
)

__NAMESPACE__ = "urn:ihe:iti:xcpd:2009"


class RespondingGatewayPortTypeRespondingGatewayPatientLocationQuery:
    style = "document"
    location = "https://example.org/RespondingGateway_Soap12"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action_required = "false"
    input = RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryInput
    output = (
        RespondingGatewayPortTypeRespondingGatewayPatientLocationQueryOutput
    )
