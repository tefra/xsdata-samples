from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_rpr_original import CtRprOriginal
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtRprChange(CtTrackChange):
    class Meta:
        name = "CT_RPrChange"

    r_pr: CtRprOriginal = field(
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
