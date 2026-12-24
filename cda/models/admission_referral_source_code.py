from __future__ import annotations

from dataclasses import dataclass

from cda.models.cd import Ce

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class AdmissionReferralSourceCode(Ce):
    class Meta:
        name = "admissionReferralSourceCode"
        namespace = "urn:hl7-org:sdtc"
