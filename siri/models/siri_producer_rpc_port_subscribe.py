from __future__ import annotations

from siri.models.siri_producer_rpc_port_subscribe_input import (
    SiriProducerRpcPortSubscribeInput,
)
from siri.models.siri_producer_rpc_port_subscribe_output import (
    SiriProducerRpcPortSubscribeOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortSubscribe:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "Subscribe"
    input = SiriProducerRpcPortSubscribeInput
    output = SiriProducerRpcPortSubscribeOutput
