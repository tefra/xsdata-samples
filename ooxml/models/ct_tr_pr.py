from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tr_pr_base import CtTrPrBase
from ooxml.models.ct_tr_pr_change import CtTrPrChange
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTrPr(CtTrPrBase):
    class Meta:
        name = "CT_TrPr"

    ins: CtTrackChange | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    del_value: CtTrackChange | None = field(
        default=None,
        metadata={
            "name": "del",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tr_pr_change: CtTrPrChange | None = field(
        default=None,
        metadata={
            "name": "trPrChange",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
