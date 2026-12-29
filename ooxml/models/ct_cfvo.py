from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.st_cfvo_type import StCfvoType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCfvo:
    class Meta:
        name = "CT_Cfvo"

    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    type_value: StCfvoType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    val: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    gte: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
