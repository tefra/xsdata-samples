from __future__ import annotations

from dataclasses import dataclass

from siri.models.vehicle_monitoring_request_structure import (
    VehicleMonitoringRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringRequest1(VehicleMonitoringRequestStructure):
    """
    Request for information about Vehicle Movements.
    """

    class Meta:
        name = "VehicleMonitoringRequest"
        namespace = "http://www.siri.org.uk/siri"
