from __future__ import annotations

from dataclasses import dataclass

from cda.models.int_pos import IntPos

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class MultipleBirthOrderNumber(IntPos):
    class Meta:
        name = "multipleBirthOrderNumber"
        namespace = "urn:hl7-org:sdtc"
