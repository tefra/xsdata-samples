from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_situation_exchange_input import (
    SiriProducerRpcPortGetSituationExchangeInput,
)
from siri.models.siri_producer_rpc_port_get_situation_exchange_output import (
    SiriProducerRpcPortGetSituationExchangeOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetSituationExchange:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetSituationExchange"
    input = SiriProducerRpcPortGetSituationExchangeInput
    output = SiriProducerRpcPortGetSituationExchangeOutput
