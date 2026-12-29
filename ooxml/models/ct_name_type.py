from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_name_list_type import CtNameListType

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
)


@dataclass(kw_only=True)
class CtNameType:
    class Meta:
        name = "CT_NameType"

    name_list: CtNameListType = field(
        metadata={
            "name": "NameList",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
        }
    )
