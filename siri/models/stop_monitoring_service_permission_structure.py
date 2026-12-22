from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_permission_structure import (
    AbstractPermissionStructure,
)
from siri.models.allow_all import AllowAll
from siri.models.extensions_1 import Extensions1
from siri.models.line_permissions import LinePermissions
from siri.models.operator_permissions import OperatorPermissions
from siri.models.stop_monitor_permission_structure import (
    StopMonitorPermissionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringServicePermissionStructure(AbstractPermissionStructure):
    """
    Type for Monitoring Service Permission.

    :ivar operator_permissions:
    :ivar line_permissions:
    :ivar stop_monitor_permissions: The monitoring points that the
        participant may access.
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
    stop_monitor_permissions: StopMonitoringServicePermissionStructure.StopMonitorPermissions = field(
        metadata={
            "name": "StopMonitorPermissions",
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
    class StopMonitorPermissions:
        """
        :ivar allow_all:
        :ivar stop_monitor_permission: Participant's permission for this
            Monitoring Point (LOGICAL DISPLAY)
        """

        allow_all: AllowAll | None = field(
            default=None,
            metadata={
                "name": "AllowAll",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        stop_monitor_permission: list[StopMonitorPermissionStructure] = field(
            default_factory=list,
            metadata={
                "name": "StopMonitorPermission",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
