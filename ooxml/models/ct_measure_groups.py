from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_measure_group import CtMeasureGroup

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMeasureGroups:
    class Meta:
        name = "CT_MeasureGroups"

    measure_group: list[CtMeasureGroup] = field(
        default_factory=list,
        metadata={
            "name": "measureGroup",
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
