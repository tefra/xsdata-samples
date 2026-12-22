from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_estimated_timetable_input import (
    SiriProducerRpcPortGetEstimatedTimetableInput,
)
from siri.models.siri_producer_rpc_port_get_estimated_timetable_output import (
    SiriProducerRpcPortGetEstimatedTimetableOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetEstimatedTimetable:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetEstimatedTimetable"
    input = SiriProducerRpcPortGetEstimatedTimetableInput
    output = SiriProducerRpcPortGetEstimatedTimetableOutput
