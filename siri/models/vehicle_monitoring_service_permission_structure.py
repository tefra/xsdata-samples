from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_permission_structure import (
    AbstractPermissionStructure,
)
from siri.models.allow_all import AllowAll
from siri.models.extensions_1 import Extensions1
from siri.models.line_permissions import LinePermissions
from siri.models.operator_permissions import OperatorPermissions
from siri.models.vehicle_monitor_permission_structure import (
    VehicleMonitorPermissionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringServicePermissionStructure(AbstractPermissionStructure):
    """
    Type for Monitoring Service Permissions.

    :ivar operator_permissions:
    :ivar line_permissions:
    :ivar vehicle_monitoring_permissions: The Vehicle Monitors (DIUSPLAY
        ASSIGNMENTs) that the participant may access.
    :ivar extensions:
    """

    operator_permissions: OperatorPermissions = field(
        metadata={
            "name": "OperatorPermissions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    line_permissions: LinePermissions = field(
        metadata={
            "name": "LinePermissions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    vehicle_monitoring_permissions: VehicleMonitoringServicePermissionStructure.VehicleMonitoringPermissions = field(
        metadata={
            "name": "VehicleMonitoringPermissions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class VehicleMonitoringPermissions:
        """
        :ivar allow_all:
        :ivar vehicle_monitor_permission: Participant's permission for
            this Vehicle Monitor (DISPLAY SSIGNMENT).
        """

        allow_all: AllowAll | None = field(
            default=None,
            metadata={
                "name": "AllowAll",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        vehicle_monitor_permission: list[VehicleMonitorPermissionStructure] = (
            field(
                default_factory=list,
                metadata={
                    "name": "VehicleMonitorPermission",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
        )
