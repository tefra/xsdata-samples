from __future__ import annotations

from dataclasses import dataclass

from cda.models.bl import Bl

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class MultipleBirthInd(Bl):
    class Meta:
        name = "multipleBirthInd"
        namespace = "urn:hl7-org:sdtc"
