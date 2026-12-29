from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_auto_filter import CtAutoFilter
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.st_pivot_filter_type import StPivotFilterType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPivotFilter:
    class Meta:
        name = "CT_PivotFilter"

    auto_filter: CtAutoFilter = field(
        metadata={
            "name": "autoFilter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    fld: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    mp_fld: int | None = field(
        default=None,
        metadata={
            "name": "mpFld",
            "type": "Attribute",
        },
    )
    type_value: StPivotFilterType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    eval_order: int = field(
        default=0,
        metadata={
            "name": "evalOrder",
            "type": "Attribute",
        },
    )
    id: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    i_measure_hier: int | None = field(
        default=None,
        metadata={
            "name": "iMeasureHier",
            "type": "Attribute",
        },
    )
    i_measure_fld: int | None = field(
        default=None,
        metadata={
            "name": "iMeasureFld",
            "type": "Attribute",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    description: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    string_value1: str | None = field(
        default=None,
        metadata={
            "name": "stringValue1",
            "type": "Attribute",
        },
    )
    string_value2: str | None = field(
        default=None,
        metadata={
            "name": "stringValue2",
            "type": "Attribute",
        },
    )
