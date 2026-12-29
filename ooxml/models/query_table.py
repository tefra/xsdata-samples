from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_query_table import CtQueryTable

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class QueryTable(CtQueryTable):
    class Meta:
        name = "queryTable"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
