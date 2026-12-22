from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.facility_monitoring_request_2 import (
    FacilityMonitoringRequest2,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetFacilityMonitoringInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: SiriProducerRpcPortGetFacilityMonitoringInput.Header | None = (
        field(
            default=None,
            metadata={
                "name": "Header",
                "type": "Element",
            },
        )
    )
    body: SiriProducerRpcPortGetFacilityMonitoringInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_facility_monitoring: FacilityMonitoringRequest2 = field(
            metadata={
                "name": "GetFacilityMonitoring",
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
