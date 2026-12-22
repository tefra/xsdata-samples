from __future__ import annotations

from siri.models.siri_producer_rpc_port_check_status_input import (
    SiriProducerRpcPortCheckStatusInput,
)
from siri.models.siri_producer_rpc_port_check_status_output import (
    SiriProducerRpcPortCheckStatusOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortCheckStatus:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "CheckStatus"
    input = SiriProducerRpcPortCheckStatusInput
    output = SiriProducerRpcPortCheckStatusOutput
