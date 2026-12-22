from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.control_action_service_permission_structure import (
    ControlActionServicePermissionStructure,
)
from siri.models.permissions_structure import PermissionsStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionPermissions(PermissionsStructure):
    """
    Participants permissions to use the service, Only returned if
    requested.

    :ivar control_action_permission: Permission for a single participant
        or all participants to use an aspect of the service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    control_action_permission: list[
        ControlActionServicePermissionStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "ControlActionPermission",
            "type": "Element",
        },
    )
