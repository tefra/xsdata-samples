from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.allow_all import AllowAll
from siri.models.operator_permission_structure import (
    OperatorPermissionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class OperatorPermissions:
    """
    The OPERATOR data that the participant may access.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    allow_all_or_operator_permission: list[
        AllowAll | OperatorPermissionStructure
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AllowAll",
                    "type": AllowAll,
                },
                {
                    "name": "OperatorPermission",
                    "type": OperatorPermissionStructure,
                },
            ),
            "min_occurs": 1,
        },
    )
