from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.permissions_structure import PermissionsStructure
from siri.models.situation_exchange_service_permission_structure import (
    SituationExchangeServicePermissionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangePermissions(PermissionsStructure):
    """
    Participant's permissions to use the service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    situation_exchange_permission: list[
        SituationExchangeServicePermissionStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "SituationExchangePermission",
            "type": "Element",
        },
    )
