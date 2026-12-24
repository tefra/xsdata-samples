from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.prpa_mt201302_uv02_non_person_living_subject import (
    PrpaMt201302Uv02NonPersonLivingSubject,
)
from ihe.models.prpa_mt201302_uv02_patient_patient_non_person_living_subject_update_mode import (
    PrpaMt201302Uv02PatientPatientNonPersonLivingSubjectUpdateMode,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaMt201302Uv02PatientPatientNonPersonLivingSubject(
    PrpaMt201302Uv02NonPersonLivingSubject
):
    class Meta:
        name = "PRPA_MT201302UV02.Patient.patientNonPersonLivingSubject"

    update_mode: (
        PrpaMt201302Uv02PatientPatientNonPersonLivingSubjectUpdateMode | None
    ) = field(
        default=None,
        metadata={
            "name": "updateMode",
            "type": "Attribute",
        },
    )
