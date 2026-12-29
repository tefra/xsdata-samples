from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_para_rpr import CtParaRpr
from ooxml.models.ct_ppr_base import CtPprBase
from ooxml.models.ct_ppr_change import CtPprChange
from ooxml.models.ct_sect_pr import CtSectPr

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPpr(CtPprBase):
    class Meta:
        name = "CT_PPr"

    r_pr: CtParaRpr | None = field(
        default=None,
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    sect_pr: CtSectPr | None = field(
        default=None,
        metadata={
            "name": "sectPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    p_pr_change: CtPprChange | None = field(
        default=None,
        metadata={
            "name": "pPrChange",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
