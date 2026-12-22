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
