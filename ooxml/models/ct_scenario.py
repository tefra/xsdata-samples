from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_input_cells import CtInputCells

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtScenario:
    class Meta:
        name = "CT_Scenario"

    input_cells: list[CtInputCells] = field(
        default_factory=list,
        metadata={
            "name": "inputCells",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    locked: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    hidden: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    user: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    comment: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
