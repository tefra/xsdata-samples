from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_tbl_overlap import StTblOverlap

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblOverlap:
    class Meta:
        name = "CT_TblOverlap"

    val: StTblOverlap = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
