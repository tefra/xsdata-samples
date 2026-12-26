from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_permission_structure import (
    AbstractPermissionStructure,
)
from siri.models.allow_all import AllowAll
from siri.models.extensions_1 import Extensions1
from siri.models.info_channel_permission_structure import (
    InfoChannelPermissionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageServicePermissionStructure(AbstractPermissionStructure):
    """
    Type for General MessageService Permission.

    :ivar info_channel_permissions: The monitoring points that the
        participant may access.
    :ivar extensions:
    """

    info_channel_permissions: GeneralMessageServicePermissionStructure.InfoChannelPermissions = field(
        metadata={
            "name": "InfoChannelPermissions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class InfoChannelPermissions:
        allow_all_or_info_channel_permission: list[
            AllowAll | InfoChannelPermissionStructure
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "AllowAll",
                        "type": AllowAll,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "InfoChannelPermission",
                        "type": InfoChannelPermissionStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
                "min_occurs": 1,
            },
        )
