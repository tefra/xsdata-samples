from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.permissions_structure import PermissionsStructure
from siri.models.stop_monitoring_service_permission_structure import (
    StopMonitoringServicePermissionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringPermissions(PermissionsStructure):
    """
    Participants permissions to use the service, Only returned if
    requested.

    :ivar stop_monitoring_permission: Permission for a single
        participant or all participants to use an aspect of the service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    stop_monitoring_permission: list[
        StopMonitoringServicePermissionStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "StopMonitoringPermission",
            "type": "Element",
        },
    )
