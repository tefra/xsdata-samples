from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ftn_edn_sep_ref import CtFtnEdnSepRef
from ooxml.models.ct_ftn_props import CtFtnProps

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFtnDocProps(CtFtnProps):
    class Meta:
        name = "CT_FtnDocProps"

    footnote: list[CtFtnEdnSepRef] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "max_occurs": 3,
        },
    )
