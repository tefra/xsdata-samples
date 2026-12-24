from __future__ import annotations

from dataclasses import dataclass

from cda.models.ts import Ts

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class DeceasedTime(Ts):
    class Meta:
        name = "deceasedTime"
        namespace = "urn:hl7-org:sdtc"
