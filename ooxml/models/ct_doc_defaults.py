from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ppr_default import CtPprDefault
from ooxml.models.ct_rpr_default import CtRprDefault

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocDefaults:
    class Meta:
        name = "CT_DocDefaults"

    r_pr_default: CtRprDefault | None = field(
        default=None,
        metadata={
            "name": "rPrDefault",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    p_pr_default: CtPprDefault | None = field(
        default=None,
        metadata={
            "name": "pPrDefault",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
