from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_siri_service_input import (
    SiriProducerRpcPortGetSiriServiceInput,
)
from siri.models.siri_producer_rpc_port_get_siri_service_output import (
    SiriProducerRpcPortGetSiriServiceOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetSiriService:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetSiriService"
    input = SiriProducerRpcPortGetSiriServiceInput
    output = SiriProducerRpcPortGetSiriServiceOutput
