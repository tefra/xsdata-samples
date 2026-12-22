from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.production_timetable_request_2 import (
    ProductionTimetableRequest2,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetProductionTimetableInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: SiriProducerRpcPortGetProductionTimetableInput.Header | None = (
        field(
            default=None,
            metadata={
                "name": "Header",
                "type": "Element",
            },
        )
    )
    body: SiriProducerRpcPortGetProductionTimetableInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_production_timetable: ProductionTimetableRequest2 = field(
            metadata={
                "name": "GetProductionTimetable",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )

    @dataclass(kw_only=True)
    class Header:
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )
