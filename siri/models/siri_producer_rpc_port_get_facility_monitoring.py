from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_facility_monitoring_input import (
    SiriProducerRpcPortGetFacilityMonitoringInput,
)
from siri.models.siri_producer_rpc_port_get_facility_monitoring_output import (
    SiriProducerRpcPortGetFacilityMonitoringOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetFacilityMonitoring:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetFacilityMonitoring"
    input = SiriProducerRpcPortGetFacilityMonitoringInput
    output = SiriProducerRpcPortGetFacilityMonitoringOutput
