from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_data_validation_error_style import (
    StDataValidationErrorStyle,
)
from ooxml.models.st_data_validation_ime_mode import StDataValidationImeMode
from ooxml.models.st_data_validation_operator import StDataValidationOperator
from ooxml.models.st_data_validation_type import StDataValidationType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDataValidation:
    class Meta:
        name = "CT_DataValidation"

    formula1: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    formula2: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    type_value: StDataValidationType = field(
        default=StDataValidationType.NONE,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    error_style: StDataValidationErrorStyle = field(
        default=StDataValidationErrorStyle.STOP,
        metadata={
            "name": "errorStyle",
            "type": "Attribute",
        },
    )
    ime_mode: StDataValidationImeMode = field(
        default=StDataValidationImeMode.NO_CONTROL,
        metadata={
            "name": "imeMode",
            "type": "Attribute",
        },
    )
    operator: StDataValidationOperator = field(
        default=StDataValidationOperator.BETWEEN,
        metadata={
            "type": "Attribute",
        },
    )
    allow_blank: bool = field(
        default=False,
        metadata={
            "name": "allowBlank",
            "type": "Attribute",
        },
    )
    show_drop_down: bool = field(
        default=False,
        metadata={
            "name": "showDropDown",
            "type": "Attribute",
        },
    )
    show_input_message: bool = field(
        default=False,
        metadata={
            "name": "showInputMessage",
            "type": "Attribute",
        },
    )
    show_error_message: bool = field(
        default=False,
        metadata={
            "name": "showErrorMessage",
            "type": "Attribute",
        },
    )
    error_title: str | None = field(
        default=None,
        metadata={
            "name": "errorTitle",
            "type": "Attribute",
        },
    )
    error: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    prompt_title: str | None = field(
        default=None,
        metadata={
            "name": "promptTitle",
            "type": "Attribute",
        },
    )
    prompt: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sqref: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
            "required": True,
        },
    )
