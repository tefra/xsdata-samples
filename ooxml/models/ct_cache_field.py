from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_field_group import CtFieldGroup
from ooxml.models.ct_shared_items import CtSharedItems
from ooxml.models.ct_x import CtX

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCacheField:
    class Meta:
        name = "CT_CacheField"

    shared_items: CtSharedItems | None = field(
        default=None,
        metadata={
            "name": "sharedItems",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    field_group: CtFieldGroup | None = field(
        default=None,
        metadata={
            "name": "fieldGroup",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    mp_map: list[CtX] = field(
        default_factory=list,
        metadata={
            "name": "mpMap",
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
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    caption: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    property_name: str | None = field(
        default=None,
        metadata={
            "name": "propertyName",
            "type": "Attribute",
        },
    )
    server_field: bool = field(
        default=False,
        metadata={
            "name": "serverField",
            "type": "Attribute",
        },
    )
    unique_list: bool = field(
        default=True,
        metadata={
            "name": "uniqueList",
            "type": "Attribute",
        },
    )
    num_fmt_id: int | None = field(
        default=None,
        metadata={
            "name": "numFmtId",
            "type": "Attribute",
        },
    )
    formula: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sql_type: int = field(
        default=0,
        metadata={
            "name": "sqlType",
            "type": "Attribute",
        },
    )
    hierarchy: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    level: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    database_field: bool = field(
        default=True,
        metadata={
            "name": "databaseField",
            "type": "Attribute",
        },
    )
    mapping_count: int | None = field(
        default=None,
        metadata={
            "name": "mappingCount",
            "type": "Attribute",
        },
    )
    member_property_field: bool = field(
        default=False,
        metadata={
            "name": "memberPropertyField",
            "type": "Attribute",
        },
    )
