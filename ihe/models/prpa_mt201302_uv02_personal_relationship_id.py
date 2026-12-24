from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ii import Ii
from ihe.models.prpa_mt201302_uv02_personal_relationship_id_update_mode import (
    PrpaMt201302Uv02PersonalRelationshipIdUpdateMode,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaMt201302Uv02PersonalRelationshipId(Ii):
    class Meta:
        name = "PRPA_MT201302UV02.PersonalRelationship.id"

    update_mode: PrpaMt201302Uv02PersonalRelationshipIdUpdateMode | None = (
        field(
            default=None,
            metadata={
                "name": "updateMode",
                "type": "Attribute",
            },
        )
    )
