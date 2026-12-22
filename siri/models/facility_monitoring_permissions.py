from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.facility_monitoring_service_permission_structure import (
    FacilityMonitoringServicePermissionStructure,
)
from siri.models.permissions_structure import PermissionsStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityMonitoringPermissions(PermissionsStructure):
    """
    Participant's permissions to use the service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    facility_monitoring_permission: list[
        FacilityMonitoringServicePermissionStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "FacilityMonitoringPermission",
            "type": "Element",
        },
    )
