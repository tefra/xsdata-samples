from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.stop_timetable_request_2 import StopTimetableRequest2

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetStopTimetableInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortGetStopTimetableInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_stop_timetable: StopTimetableRequest2 = field(
            metadata={
                "name": "GetStopTimetable",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
