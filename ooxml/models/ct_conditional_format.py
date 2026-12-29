from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_pivot_areas import CtPivotAreas
from ooxml.models.st_scope import StScope
from ooxml.models.st_type import StType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtConditionalFormat:
    class Meta:
        name = "CT_ConditionalFormat"

    pivot_areas: CtPivotAreas = field(
        metadata={
            "name": "pivotAreas",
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
    scope: StScope = field(
        default=StScope.SELECTION,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: StType = field(
        default=StType.NONE,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    priority: int = field(
        metadata={
            "type": "Attribute",
        }
    )
