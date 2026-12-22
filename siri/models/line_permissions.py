from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.allow_all import AllowAll
from siri.models.line_permission_structure import LinePermissionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class LinePermissions:
    """
    The LINEs that the participant may access.

    :ivar allow_all:
    :ivar line_permission: Participant's permission for this LINE.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    allow_all: AllowAll | None = field(
        default=None,
        metadata={
            "name": "AllowAll",
            "type": "Element",
        },
    )
    line_permission: list[LinePermissionStructure] = field(
        default_factory=list,
        metadata={
            "name": "LinePermission",
            "type": "Element",
        },
    )
