from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_stop_timetable_input import (
    SiriProducerRpcPortGetStopTimetableInput,
)
from siri.models.siri_producer_rpc_port_get_stop_timetable_output import (
    SiriProducerRpcPortGetStopTimetableOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetStopTimetable:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetStopTimetable"
    input = SiriProducerRpcPortGetStopTimetableInput
    output = SiriProducerRpcPortGetStopTimetableOutput
