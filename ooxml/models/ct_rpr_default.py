from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_rpr_2 import CtRpr2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtRprDefault:
    class Meta:
        name = "CT_RPrDefault"

    r_pr: CtRpr2 | None = field(
        default=None,
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
