from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_dxf import CtDxf

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDxfs:
    class Meta:
        name = "CT_Dxfs"

    dxf: list[CtDxf] = field(
        default_factory=list,
        metadata={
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
