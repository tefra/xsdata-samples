from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_name_list_type import CtNameListType

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
)


@dataclass(kw_only=True)
class CtNameOrCorporateType:
    class Meta:
        name = "CT_NameOrCorporateType"

    name_list_or_corporate: CtNameListType | str | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "NameList",
                    "type": CtNameListType,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
                {
                    "name": "Corporate",
                    "type": str,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
                },
            ),
        },
    )
