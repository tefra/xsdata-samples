from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_query_table_deleted_fields import (
    CtQueryTableDeletedFields,
)
from ooxml.models.ct_query_table_fields import CtQueryTableFields
from ooxml.models.ct_sort_state import CtSortState

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtQueryTableRefresh:
    class Meta:
        name = "CT_QueryTableRefresh"

    query_table_fields: CtQueryTableFields = field(
        metadata={
            "name": "queryTableFields",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    query_table_deleted_fields: CtQueryTableDeletedFields | None = field(
        default=None,
        metadata={
            "name": "queryTableDeletedFields",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sort_state: CtSortState | None = field(
        default=None,
        metadata={
            "name": "sortState",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    preserve_sort_filter_layout: bool = field(
        default=True,
        metadata={
            "name": "preserveSortFilterLayout",
            "type": "Attribute",
        },
    )
    field_id_wrapped: bool = field(
        default=False,
        metadata={
            "name": "fieldIdWrapped",
            "type": "Attribute",
        },
    )
    headers_in_last_refresh: bool = field(
        default=True,
        metadata={
            "name": "headersInLastRefresh",
            "type": "Attribute",
        },
    )
    minimum_version: int = field(
        default=0,
        metadata={
            "name": "minimumVersion",
            "type": "Attribute",
        },
    )
    next_id: int = field(
        default=1,
        metadata={
            "name": "nextId",
            "type": "Attribute",
        },
    )
    unbound_columns_left: int = field(
        default=0,
        metadata={
            "name": "unboundColumnsLeft",
            "type": "Attribute",
        },
    )
    unbound_columns_right: int = field(
        default=0,
        metadata={
            "name": "unboundColumnsRight",
            "type": "Attribute",
        },
    )
