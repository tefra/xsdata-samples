from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tr_pr_base import CtTrPrBase
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTrPrChange(CtTrackChange):
    class Meta:
        name = "CT_TrPrChange"

    tr_pr: CtTrPrBase = field(
        metadata={
            "name": "trPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
