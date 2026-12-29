from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_fields_usage import CtFieldsUsage
from ooxml.models.ct_group_levels import CtGroupLevels

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCacheHierarchy:
    class Meta:
        name = "CT_CacheHierarchy"

    fields_usage: CtFieldsUsage | None = field(
        default=None,
        metadata={
            "name": "fieldsUsage",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    group_levels: CtGroupLevels | None = field(
        default=None,
        metadata={
            "name": "groupLevels",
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
    unique_name: str = field(
        metadata={
            "name": "uniqueName",
            "type": "Attribute",
        }
    )
    caption: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    measure: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    set: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    parent_set: int | None = field(
        default=None,
        metadata={
            "name": "parentSet",
            "type": "Attribute",
        },
    )
    icon_set: int = field(
        default=0,
        metadata={
            "name": "iconSet",
            "type": "Attribute",
        },
    )
    attribute: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    time: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    key_attribute: bool = field(
        default=False,
        metadata={
            "name": "keyAttribute",
            "type": "Attribute",
        },
    )
    default_member_unique_name: str | None = field(
        default=None,
        metadata={
            "name": "defaultMemberUniqueName",
            "type": "Attribute",
        },
    )
    all_unique_name: str | None = field(
        default=None,
        metadata={
            "name": "allUniqueName",
            "type": "Attribute",
        },
    )
    all_caption: str | None = field(
        default=None,
        metadata={
            "name": "allCaption",
            "type": "Attribute",
        },
    )
    dimension_unique_name: str | None = field(
        default=None,
        metadata={
            "name": "dimensionUniqueName",
            "type": "Attribute",
        },
    )
    display_folder: str | None = field(
        default=None,
        metadata={
            "name": "displayFolder",
            "type": "Attribute",
        },
    )
    measure_group: str | None = field(
        default=None,
        metadata={
            "name": "measureGroup",
            "type": "Attribute",
        },
    )
    measures: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    count: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    one_field: bool = field(
        default=False,
        metadata={
            "name": "oneField",
            "type": "Attribute",
        },
    )
    member_value_datatype: int | None = field(
        default=None,
        metadata={
            "name": "memberValueDatatype",
            "type": "Attribute",
        },
    )
    unbalanced: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    unbalanced_group: bool | None = field(
        default=None,
        metadata={
            "name": "unbalancedGroup",
            "type": "Attribute",
        },
    )
    hidden: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
