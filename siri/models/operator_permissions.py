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

    :ivar allow_all:
    :ivar operator_permission: Participant's permission for this
        OPERATOR.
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
    operator_permission: list[OperatorPermissionStructure] = field(
        default_factory=list,
        metadata={
            "name": "OperatorPermission",
            "type": "Element",
        },
    )
