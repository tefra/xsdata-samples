from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.authority_for_navaid_equipment import (
    AuthorityForNavaidEquipment,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AuthorityForNavaidEquipmentPropertyType(AbstractAixmpropertyType):
    authority_for_navaid_equipment: AuthorityForNavaidEquipment | None = field(
        metadata={
            "name": "AuthorityForNavaidEquipment",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
