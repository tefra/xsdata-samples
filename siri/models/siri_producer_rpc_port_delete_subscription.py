from __future__ import annotations

from siri.models.siri_producer_rpc_port_delete_subscription_input import (
    SiriProducerRpcPortDeleteSubscriptionInput,
)
from siri.models.siri_producer_rpc_port_delete_subscription_output import (
    SiriProducerRpcPortDeleteSubscriptionOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortDeleteSubscription:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "DeleteSubscription"
    input = SiriProducerRpcPortDeleteSubscriptionInput
    output = SiriProducerRpcPortDeleteSubscriptionOutput
