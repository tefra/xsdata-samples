from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_capabilities_input import (
    SiriProducerRpcPortGetCapabilitiesInput,
)
from siri.models.siri_producer_rpc_port_get_capabilities_output import (
    SiriProducerRpcPortGetCapabilitiesOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetCapabilities:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetCapabilities"
    input = SiriProducerRpcPortGetCapabilitiesInput
    output = SiriProducerRpcPortGetCapabilitiesOutput
