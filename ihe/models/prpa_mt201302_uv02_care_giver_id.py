from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ii import Ii
from ihe.models.prpa_mt201302_uv02_care_giver_id_update_mode import (
    PrpaMt201302Uv02CareGiverIdUpdateMode,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaMt201302Uv02CareGiverId(Ii):
    class Meta:
        name = "PRPA_MT201302UV02.CareGiver.id"

    update_mode: PrpaMt201302Uv02CareGiverIdUpdateMode | None = field(
        default=None,
        metadata={
            "name": "updateMode",
            "type": "Attribute",
        },
    )
