from __future__ import annotations

from dataclasses import dataclass

from cda.models.tel import Tel

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class Telecom(Tel):
    class Meta:
        name = "telecom"
        namespace = "urn:hl7-org:sdtc"
