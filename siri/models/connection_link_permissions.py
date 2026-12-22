from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.allow_all import AllowAll
from siri.models.connection_link_permission_structure import (
    ConnectionLinkPermissionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionLinkPermissions:
    """
    The CONNECTION links that the participant may access.

    :ivar allow_all:
    :ivar connection_link_permission: Participant's permission for this
        CONNECTION link.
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
    connection_link_permission: list[ConnectionLinkPermissionStructure] = (
        field(
            default_factory=list,
            metadata={
                "name": "ConnectionLinkPermission",
                "type": "Element",
            },
        )
    )
