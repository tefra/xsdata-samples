from __future__ import annotations

from dataclasses import dataclass

from aixm.models.authority_for_navaid_equipment_type import (
    AuthorityForNavaidEquipmentType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AuthorityForNavaidEquipment(AuthorityForNavaidEquipmentType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
