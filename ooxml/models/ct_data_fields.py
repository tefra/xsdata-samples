from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_data_field import CtDataField

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDataFields:
    class Meta:
        name = "CT_DataFields"

    data_field: list[CtDataField] = field(
        default_factory=list,
        metadata={
            "name": "dataField",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
