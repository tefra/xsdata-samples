from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.permissions_structure import PermissionsStructure
from siri.models.stop_timetable_service_permission_structure import (
    StopTimetableServicePermissionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopTimetablePermissions(PermissionsStructure):
    """
    Participant's permissions to use the service.

    :ivar stop_timetable_permission: Permission for a single participant
        or all participants to use an aspect of the service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    stop_timetable_permission: list[
        StopTimetableServicePermissionStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "StopTimetablePermission",
            "type": "Element",
        },
    )
