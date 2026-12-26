from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.allow_all import AllowAll
from siri.models.line_permission_structure import LinePermissionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class LinePermissions:
    """
    The LINEs that the participant may access.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    allow_all_or_line_permission: list[AllowAll | LinePermissionStructure] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "AllowAll",
                        "type": AllowAll,
                    },
                    {
                        "name": "LinePermission",
                        "type": LinePermissionStructure,
                    },
                ),
                "min_occurs": 1,
            },
        )
    )
