from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.estimated_timetable_request_2 import (
    EstimatedTimetableRequest2,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetEstimatedTimetableInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortGetEstimatedTimetableInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_estimated_timetable: EstimatedTimetableRequest2 = field(
            metadata={
                "name": "GetEstimatedTimetable",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
