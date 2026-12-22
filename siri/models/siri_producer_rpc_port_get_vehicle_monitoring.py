from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_vehicle_monitoring_input import (
    SiriProducerRpcPortGetVehicleMonitoringInput,
)
from siri.models.siri_producer_rpc_port_get_vehicle_monitoring_output import (
    SiriProducerRpcPortGetVehicleMonitoringOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetVehicleMonitoring:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetVehicleMonitoring"
    input = SiriProducerRpcPortGetVehicleMonitoringInput
    output = SiriProducerRpcPortGetVehicleMonitoringOutput
