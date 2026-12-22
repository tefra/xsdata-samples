from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.permissions_structure import PermissionsStructure
from siri.models.vehicle_monitoring_service_permission_structure import (
    VehicleMonitoringServicePermissionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringPermissions(PermissionsStructure):
    """
    Participant's permissions to use the service.

    :ivar vehicle_monitoring_permission: Permissions for use of VEHICLE
        MONITORING. Can be used to specify which Consumers can see which
        vehicles
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    vehicle_monitoring_permission: list[
        VehicleMonitoringServicePermissionStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "VehicleMonitoringPermission",
            "type": "Element",
        },
    )
