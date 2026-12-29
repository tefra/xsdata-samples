from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_groups import CtGroups

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtGroupLevel:
    class Meta:
        name = "CT_GroupLevel"

    groups: CtGroups | None = field(
        default=None,
        metadata={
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
    caption: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    user: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    custom_roll_up: bool = field(
        default=False,
        metadata={
            "name": "customRollUp",
            "type": "Attribute",
        },
    )
