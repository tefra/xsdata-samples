from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_cell_formula_type import StCellFormulaType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCellFormula:
    class Meta:
        name = "CT_CellFormula"

    value: str = field()
    t: StCellFormulaType = field(
        default=StCellFormulaType.NORMAL,
        metadata={
            "type": "Attribute",
        },
    )
    aca: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dt2_d: bool = field(
        default=False,
        metadata={
            "name": "dt2D",
            "type": "Attribute",
        },
    )
    dtr: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    del1: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    del2: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    r1: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    r2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ca: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    si: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    bx: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
