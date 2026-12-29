from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtIgnoredError:
    class Meta:
        name = "CT_IgnoredError"

    sqref: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
            "required": True,
        },
    )
    eval_error: bool = field(
        default=False,
        metadata={
            "name": "evalError",
            "type": "Attribute",
        },
    )
    two_digit_text_year: bool = field(
        default=False,
        metadata={
            "name": "twoDigitTextYear",
            "type": "Attribute",
        },
    )
    number_stored_as_text: bool = field(
        default=False,
        metadata={
            "name": "numberStoredAsText",
            "type": "Attribute",
        },
    )
    formula: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    formula_range: bool = field(
        default=False,
        metadata={
            "name": "formulaRange",
            "type": "Attribute",
        },
    )
    unlocked_formula: bool = field(
        default=False,
        metadata={
            "name": "unlockedFormula",
            "type": "Attribute",
        },
    )
    empty_cell_reference: bool = field(
        default=False,
        metadata={
            "name": "emptyCellReference",
            "type": "Attribute",
        },
    )
    list_data_validation: bool = field(
        default=False,
        metadata={
            "name": "listDataValidation",
            "type": "Attribute",
        },
    )
    calculated_column: bool = field(
        default=False,
        metadata={
            "name": "calculatedColumn",
            "type": "Attribute",
        },
    )
