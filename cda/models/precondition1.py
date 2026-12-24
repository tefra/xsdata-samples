from __future__ import annotations

from dataclasses import dataclass

from cda.models.precondition1_1 import Precondition11

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class Precondition1(Precondition11):
    class Meta:
        name = "precondition1"
        namespace = "urn:hl7-org:sdtc"
