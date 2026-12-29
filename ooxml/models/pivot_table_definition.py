from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_pivot_table_definition import CtPivotTableDefinition

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class PivotTableDefinition(CtPivotTableDefinition):
    class Meta:
        name = "pivotTableDefinition"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
