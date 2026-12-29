from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCellStyle:
    class Meta:
        name = "CT_CellStyle"

    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    xf_id: int = field(
        metadata={
            "name": "xfId",
            "type": "Attribute",
        }
    )
    builtin_id: int | None = field(
        default=None,
        metadata={
            "name": "builtinId",
            "type": "Attribute",
        },
    )
    i_level: int | None = field(
        default=None,
        metadata={
            "name": "iLevel",
            "type": "Attribute",
        },
    )
    hidden: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    custom_builtin: bool | None = field(
        default=None,
        metadata={
            "name": "customBuiltin",
            "type": "Attribute",
        },
    )
