from __future__ import annotations

from dataclasses import dataclass

from cda.models.sdtc_patient import SdtcPatient

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class Patient(SdtcPatient):
    class Meta:
        name = "patient"
        namespace = "urn:hl7-org:sdtc"
