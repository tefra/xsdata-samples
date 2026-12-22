from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.vehicle_monitoring_request_2 import VehicleMonitoringRequest2

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetVehicleMonitoringInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortGetVehicleMonitoringInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_vehicle_monitoring: VehicleMonitoringRequest2 = field(
            metadata={
                "name": "GetVehicleMonitoring",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
