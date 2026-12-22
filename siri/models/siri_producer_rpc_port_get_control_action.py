from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_control_action_input import (
    SiriProducerRpcPortGetControlActionInput,
)
from siri.models.siri_producer_rpc_port_get_control_action_output import (
    SiriProducerRpcPortGetControlActionOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetControlAction:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetControlAction"
    input = SiriProducerRpcPortGetControlActionInput
    output = SiriProducerRpcPortGetControlActionOutput
