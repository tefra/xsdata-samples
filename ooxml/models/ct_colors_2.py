from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_indexed_colors import CtIndexedColors
from ooxml.models.ct_mrucolors import CtMrucolors

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtColors2:
    class Meta:
        name = "CT_Colors"

    indexed_colors: CtIndexedColors | None = field(
        default=None,
        metadata={
            "name": "indexedColors",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    mru_colors: CtMrucolors | None = field(
        default=None,
        metadata={
            "name": "mruColors",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
