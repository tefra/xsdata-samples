from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_rpr_elt import CtRprElt

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRelt:
    class Meta:
        name = "CT_RElt"

    r_pr: CtRprElt | None = field(
        default=None,
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    t: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
