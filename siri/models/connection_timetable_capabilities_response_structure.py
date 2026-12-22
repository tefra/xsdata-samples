from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_capabilities_response_structure import (
    AbstractServiceCapabilitiesResponseStructure,
)
from siri.models.connection_service_permission_structure import (
    ConnectionServicePermissionStructure,
)
from siri.models.connection_timetable_service_capabilities import (
    ConnectionTimetableServiceCapabilities,
)
from siri.models.extensions_1 import Extensions1
from siri.models.permissions_structure import PermissionsStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionTimetableCapabilitiesResponseStructure(
    AbstractServiceCapabilitiesResponseStructure
):
    """
    Type for Delivery for Connection TimetableService.

    :ivar connection_timetable_service_capabilities:
    :ivar connection_timetable_permissions: Participant's permissions to
        use the service, Only returned if requested.
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    connection_timetable_service_capabilities: (
        ConnectionTimetableServiceCapabilities | None
    ) = field(
        default=None,
        metadata={
            "name": "ConnectionTimetableServiceCapabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_timetable_permissions: (
        ConnectionTimetableCapabilitiesResponseStructure.ConnectionTimetablePermissions
        | None
    ) = field(
        default=None,
        metadata={
            "name": "ConnectionTimetablePermissions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class ConnectionTimetablePermissions(PermissionsStructure):
        """
        :ivar connection_timetable_permission: Permission for a single
            participant or all participants to use an aspect of the
            service.
        """

        connection_timetable_permission: list[
            ConnectionServicePermissionStructure
        ] = field(
            default_factory=list,
            metadata={
                "name": "ConnectionTimetablePermission",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
