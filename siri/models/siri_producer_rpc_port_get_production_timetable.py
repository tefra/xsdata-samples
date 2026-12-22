from __future__ import annotations

from siri.models.siri_producer_rpc_port_get_production_timetable_input import (
    SiriProducerRpcPortGetProductionTimetableInput,
)
from siri.models.siri_producer_rpc_port_get_production_timetable_output import (
    SiriProducerRpcPortGetProductionTimetableOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortGetProductionTimetable:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "GetProductionTimetable"
    input = SiriProducerRpcPortGetProductionTimetableInput
    output = SiriProducerRpcPortGetProductionTimetableOutput
