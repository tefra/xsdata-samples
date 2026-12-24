from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cs import Cs
from ihe.models.prpa_mt201302_uv02_patient_status_code_update_mode import (
    PrpaMt201302Uv02PatientStatusCodeUpdateMode,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaMt201302Uv02PatientStatusCode(Cs):
    class Meta:
        name = "PRPA_MT201302UV02.Patient.statusCode"

    update_mode: PrpaMt201302Uv02PatientStatusCodeUpdateMode | None = field(
        default=None,
        metadata={
            "name": "updateMode",
            "type": "Attribute",
        },
    )
