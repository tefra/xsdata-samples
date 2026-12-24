from __future__ import annotations

from dataclasses import dataclass

from cda.models.ts import Ts

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class BirthTime(Ts):
    class Meta:
        name = "birthTime"
        namespace = "urn:hl7-org:sdtc"
