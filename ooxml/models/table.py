from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_table_2 import CtTable2

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class Table(CtTable2):
    class Meta:
        name = "table"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
