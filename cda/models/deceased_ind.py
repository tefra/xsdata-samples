from __future__ import annotations

from dataclasses import dataclass

from cda.models.bl import Bl

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class DeceasedInd(Bl):
    class Meta:
        name = "deceasedInd"
        namespace = "urn:hl7-org:sdtc"
