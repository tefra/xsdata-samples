from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.sxcm_ts import SxcmTs

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class SxprTs(SxcmTs):
    class Meta:
        name = "SXPR_TS"

    comp: list[SxcmTs] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 2,
        },
    )
