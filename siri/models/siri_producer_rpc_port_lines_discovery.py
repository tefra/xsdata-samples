from __future__ import annotations

from siri.models.siri_producer_rpc_port_lines_discovery_input import (
    SiriProducerRpcPortLinesDiscoveryInput,
)
from siri.models.siri_producer_rpc_port_lines_discovery_output import (
    SiriProducerRpcPortLinesDiscoveryOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortLinesDiscovery:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "LinesDiscovery"
    input = SiriProducerRpcPortLinesDiscoveryInput
    output = SiriProducerRpcPortLinesDiscoveryOutput
