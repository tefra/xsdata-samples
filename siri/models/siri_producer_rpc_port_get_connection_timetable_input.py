from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_timetable_request_2 import (
    ConnectionTimetableRequest2,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetConnectionTimetableInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortGetConnectionTimetableInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_connection_timetable: ConnectionTimetableRequest2 = field(
            metadata={
                "name": "GetConnectionTimetable",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
