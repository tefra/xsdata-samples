from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_workbook import CtWorkbook

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class Workbook(CtWorkbook):
    class Meta:
        name = "workbook"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
