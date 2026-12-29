from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ppr_base import CtPprBase
from ooxml.models.ct_ppr_change import CtPprChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPprGeneral(CtPprBase):
    class Meta:
        name = "CT_PPrGeneral"

    p_pr_change: CtPprChange | None = field(
        default=None,
        metadata={
            "name": "pPrChange",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
