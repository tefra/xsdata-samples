from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_table_style_list import CtTableStyleList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class TblStyleLst(CtTableStyleList):
    class Meta:
        name = "tblStyleLst"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/main"
