from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ii import Ii
from ihe.models.prpa_mt201302_uv02_non_person_living_subject_id_update_mode import (
    PrpaMt201302Uv02NonPersonLivingSubjectIdUpdateMode,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaMt201302Uv02NonPersonLivingSubjectId(Ii):
    class Meta:
        name = "PRPA_MT201302UV02.NonPersonLivingSubject.id"

    update_mode: PrpaMt201302Uv02NonPersonLivingSubjectIdUpdateMode | None = (
        field(
            default=None,
            metadata={
                "name": "updateMode",
                "type": "Attribute",
            },
        )
    )
