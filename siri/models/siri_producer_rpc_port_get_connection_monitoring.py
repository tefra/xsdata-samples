from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_connection_monitoring_input import (
    SiriProducerRpcPortGetConnectionMonitoringInput,
)
from siri.models.siri_producer_rpc_port_get_connection_monitoring_output import (
    SiriProducerRpcPortGetConnectionMonitoringOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetConnectionMonitoring:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetConnectionMonitoring"
    input = SiriProducerRpcPortGetConnectionMonitoringInput
    output = SiriProducerRpcPortGetConnectionMonitoringOutput
