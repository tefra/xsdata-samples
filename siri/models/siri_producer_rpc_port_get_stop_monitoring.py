from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_stop_monitoring_input import (
    SiriProducerRpcPortGetStopMonitoringInput,
)
from siri.models.siri_producer_rpc_port_get_stop_monitoring_output import (
    SiriProducerRpcPortGetStopMonitoringOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetStopMonitoring:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetStopMonitoring"
    input = SiriProducerRpcPortGetStopMonitoringInput
    output = SiriProducerRpcPortGetStopMonitoringOutput
