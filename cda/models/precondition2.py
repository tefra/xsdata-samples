from __future__ import annotations

from dataclasses import dataclass

from cda.models.precondition2_1 import Precondition21

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class Precondition2(Precondition21):
    class Meta:
        name = "precondition2"
        namespace = "urn:hl7-org:sdtc"
