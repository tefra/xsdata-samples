from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_data_validation import CtDataValidation

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDataValidations:
    class Meta:
        name = "CT_DataValidations"

    data_validation: list[CtDataValidation] = field(
        default_factory=list,
        metadata={
            "name": "dataValidation",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    disable_prompts: bool = field(
        default=False,
        metadata={
            "name": "disablePrompts",
            "type": "Attribute",
        },
    )
    x_window: int | None = field(
        default=None,
        metadata={
            "name": "xWindow",
            "type": "Attribute",
        },
    )
    y_window: int | None = field(
        default=None,
        metadata={
            "name": "yWindow",
            "type": "Attribute",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
