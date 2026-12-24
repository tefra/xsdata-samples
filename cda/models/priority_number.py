from __future__ import annotations

from dataclasses import dataclass

from cda.models.int_mod import Int

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class PriorityNumber(Int):
    class Meta:
        name = "priorityNumber"
        namespace = "urn:hl7-org:sdtc"
