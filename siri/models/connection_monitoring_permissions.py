from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_service_permission_structure import (
    ConnectionServicePermissionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringPermissions:
    """
    Participants permissions to use the service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    connection_monitoring_permission: list[
        ConnectionServicePermissionStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionMonitoringPermission",
            "type": "Element",
        },
    )
