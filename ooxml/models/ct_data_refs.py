from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_data_ref import CtDataRef

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDataRefs:
    class Meta:
        name = "CT_DataRefs"

    data_ref: list[CtDataRef] = field(
        default_factory=list,
        metadata={
            "name": "dataRef",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
