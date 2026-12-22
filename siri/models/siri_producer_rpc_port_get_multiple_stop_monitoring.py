from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_multiple_stop_monitoring_input import (
    SiriProducerRpcPortGetMultipleStopMonitoringInput,
)
from siri.models.siri_producer_rpc_port_get_multiple_stop_monitoring_output import (
    SiriProducerRpcPortGetMultipleStopMonitoringOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetMultipleStopMonitoring:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetMultipleStopMonitoring"
    input = SiriProducerRpcPortGetMultipleStopMonitoringInput
    output = SiriProducerRpcPortGetMultipleStopMonitoringOutput
