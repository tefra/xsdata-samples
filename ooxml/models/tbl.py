from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_table_1 import CtTable1

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class Tbl(CtTable1):
    class Meta:
        name = "tbl"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/main"
