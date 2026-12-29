from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cf_rule import CtCfRule
from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtConditionalFormatting:
    class Meta:
        name = "CT_ConditionalFormatting"

    cf_rule: list[CtCfRule] = field(
        default_factory=list,
        metadata={
            "name": "cfRule",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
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
    pivot: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    sqref: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
