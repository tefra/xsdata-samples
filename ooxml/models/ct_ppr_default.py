from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ppr_general import CtPprGeneral

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPprDefault:
    class Meta:
        name = "CT_PPrDefault"

    p_pr: CtPprGeneral | None = field(
        default=None,
        metadata={
            "name": "pPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
