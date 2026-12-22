from __future__ import annotations

from dataclasses import dataclass

from siri.models.facility_monitoring_request_structure import (
    FacilityMonitoringRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityMonitoringRequest1(FacilityMonitoringRequestStructure):
    """
    Request for information about Facilities status.
    """

    class Meta:
        name = "FacilityMonitoringRequest"
        namespace = "http://www.siri.org.uk/siri"
