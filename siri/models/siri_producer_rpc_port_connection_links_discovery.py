from __future__ import annotations

from siri.models.siri_producer_rpc_port_connection_links_discovery_input import (
    SiriProducerRpcPortConnectionLinksDiscoveryInput,
)
from siri.models.siri_producer_rpc_port_connection_links_discovery_output import (
    SiriProducerRpcPortConnectionLinksDiscoveryOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortConnectionLinksDiscovery:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "ConnectionLinksDiscovery"
    input = SiriProducerRpcPortConnectionLinksDiscoveryInput
    output = SiriProducerRpcPortConnectionLinksDiscoveryOutput
