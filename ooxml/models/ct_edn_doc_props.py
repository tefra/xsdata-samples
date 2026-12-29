from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_edn_props import CtEdnProps
from ooxml.models.ct_ftn_edn_sep_ref import CtFtnEdnSepRef

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtEdnDocProps(CtEdnProps):
    class Meta:
        name = "CT_EdnDocProps"

    endnote: list[CtFtnEdnSepRef] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "max_occurs": 3,
        },
    )
