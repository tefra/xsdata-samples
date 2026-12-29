from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_para_rpr_original import CtParaRprOriginal
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtParaRprChange(CtTrackChange):
    class Meta:
        name = "CT_ParaRPrChange"

    r_pr: CtParaRprOriginal = field(
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
