from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_query_table_field import CtQueryTableField

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtQueryTableFields:
    class Meta:
        name = "CT_QueryTableFields"

    query_table_field: list[CtQueryTableField] = field(
        default_factory=list,
        metadata={
            "name": "queryTableField",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
