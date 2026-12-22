from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.permissions_structure import PermissionsStructure
from siri.models.production_timetable_permission import (
    ProductionTimetablePermission,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductionTimetablePermissions(PermissionsStructure):
    """
    Participant's permissions to use the service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    production_timetable_permission: list[ProductionTimetablePermission] = (
        field(
            default_factory=list,
            metadata={
                "name": "ProductionTimetablePermission",
                "type": "Element",
            },
        )
    )
