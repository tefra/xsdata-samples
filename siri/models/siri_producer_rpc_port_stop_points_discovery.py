from __future__ import annotations

from siri.models.siri_producer_rpc_port_stop_points_discovery_input import (
    SiriProducerRpcPortStopPointsDiscoveryInput,
)
from siri.models.siri_producer_rpc_port_stop_points_discovery_output import (
    SiriProducerRpcPortStopPointsDiscoveryOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortStopPointsDiscovery:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "StopPointsDiscovery"
    input = SiriProducerRpcPortStopPointsDiscoveryInput
    output = SiriProducerRpcPortStopPointsDiscoveryOutput
