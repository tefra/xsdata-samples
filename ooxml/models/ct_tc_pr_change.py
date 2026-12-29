from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tc_pr_inner import CtTcPrInner
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTcPrChange(CtTrackChange):
    class Meta:
        name = "CT_TcPrChange"

    tc_pr: CtTcPrInner = field(
        metadata={
            "name": "tcPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
