from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_rpr_2 import CtRpr2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtSdtEndPr:
    class Meta:
        name = "CT_SdtEndPr"

    r_pr: list[CtRpr2] = field(
        default_factory=list,
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
