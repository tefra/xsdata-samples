from __future__ import annotations

from dataclasses import dataclass

from siri.models.facility_monitoring_service_capabilities_structure import (
    FacilityMonitoringServiceCapabilitiesStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityMonitoringServiceCapabilities(
    FacilityMonitoringServiceCapabilitiesStructure
):
    """
    Capabilities of Vehicle Monitoring Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
