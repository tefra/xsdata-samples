from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_person_type import CtPersonType

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
)


@dataclass(kw_only=True)
class CtNameListType:
    class Meta:
        name = "CT_NameListType"

    person: list[CtPersonType] = field(
        default_factory=list,
        metadata={
            "name": "Person",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
            "min_occurs": 1,
        },
    )
