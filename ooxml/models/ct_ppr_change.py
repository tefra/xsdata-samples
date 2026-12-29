from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ppr_base import CtPprBase
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPprChange(CtTrackChange):
    class Meta:
        name = "CT_PPrChange"

    p_pr: CtPprBase = field(
        metadata={
            "name": "pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
