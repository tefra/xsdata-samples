from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_tbl_layout_type import StTblLayoutType

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblLayoutType:
    class Meta:
        name = "CT_TblLayoutType"

    type_value: StTblLayoutType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
