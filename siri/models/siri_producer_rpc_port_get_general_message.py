from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_general_message_input import (
    SiriProducerRpcPortGetGeneralMessageInput,
)
from siri.models.siri_producer_rpc_port_get_general_message_output import (
    SiriProducerRpcPortGetGeneralMessageOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetGeneralMessage:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetGeneralMessage"
    input = SiriProducerRpcPortGetGeneralMessageInput
    output = SiriProducerRpcPortGetGeneralMessageOutput
