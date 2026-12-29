from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_tbl_width import StTblWidth

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblWidth:
    class Meta:
        name = "CT_TblWidth"

    w: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    type_value: StTblWidth | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
