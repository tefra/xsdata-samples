from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_connection_timetable_input import (
    SiriProducerRpcPortGetConnectionTimetableInput,
)
from siri.models.siri_producer_rpc_port_get_connection_timetable_output import (
    SiriProducerRpcPortGetConnectionTimetableOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetConnectionTimetable:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetConnectionTimetable"
    input = SiriProducerRpcPortGetConnectionTimetableInput
    output = SiriProducerRpcPortGetConnectionTimetableOutput
