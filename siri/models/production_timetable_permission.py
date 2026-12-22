from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_service_permission_structure import (
    ConnectionServicePermissionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductionTimetablePermission(ConnectionServicePermissionStructure):
    """
    Permission for a single participant or all participants to use an
    aspect of the service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
