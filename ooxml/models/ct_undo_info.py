from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_formula_expression import StFormulaExpression

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtUndoInfo:
    class Meta:
        name = "CT_UndoInfo"

    index: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    exp: StFormulaExpression = field(
        metadata={
            "type": "Attribute",
        }
    )
    ref3_d: bool = field(
        default=False,
        metadata={
            "name": "ref3D",
            "type": "Attribute",
        },
    )
    array: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    v: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    nf: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    cs: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    dr: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    dn: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    r: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    s_id: int | None = field(
        default=None,
        metadata={
            "name": "sId",
            "type": "Attribute",
        },
    )
