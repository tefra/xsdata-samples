from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_service_permission_structure import (
    ConnectionServicePermissionStructure,
)
from siri.models.permissions_structure import PermissionsStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedTimetablePermissions(PermissionsStructure):
    """
    Participant's permissions to use the service.

    :ivar estimated_timetable_permission: Permission for a single
        participant or all participants to use an aspect of the service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    estimated_timetable_permission: list[
        ConnectionServicePermissionStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "EstimatedTimetablePermission",
            "type": "Element",
        },
    )
