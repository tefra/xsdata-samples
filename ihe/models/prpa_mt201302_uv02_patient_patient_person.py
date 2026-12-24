from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.prpa_mt201302_uv02_patient_patient_person_update_mode import (
    PrpaMt201302Uv02PatientPatientPersonUpdateMode,
)
from ihe.models.prpa_mt201302_uv02_person import PrpaMt201302Uv02Person

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaMt201302Uv02PatientPatientPerson(PrpaMt201302Uv02Person):
    class Meta:
        name = "PRPA_MT201302UV02.Patient.patientPerson"

    update_mode: PrpaMt201302Uv02PatientPatientPersonUpdateMode | None = field(
        default=None,
        metadata={
            "name": "updateMode",
            "type": "Attribute",
        },
    )
