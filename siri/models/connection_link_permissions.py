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
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    allow_all_or_connection_link_permission: list[
        AllowAll | ConnectionLinkPermissionStructure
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
                    "name": "ConnectionLinkPermission",
                    "type": ConnectionLinkPermissionStructure,
                },
            ),
            "min_occurs": 1,
        },
    )
