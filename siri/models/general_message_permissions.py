from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.general_message_service_permission_structure import (
    GeneralMessageServicePermissionStructure,
)
from siri.models.permissions_structure import PermissionsStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessagePermissions(PermissionsStructure):
    """
    Participant's permissions to use the service.

    :ivar general_message_permission: Permission or a single participant
        or all participants.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    general_message_permission: list[
        GeneralMessageServicePermissionStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "GeneralMessagePermission",
            "type": "Element",
        },
    )
