from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pcdkpi import CtPcdkpi

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPcdkpis:
    class Meta:
        name = "CT_PCDKPIs"

    kpi: list[CtPcdkpi] = field(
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
