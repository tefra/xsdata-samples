from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_3 import CtColor3
from ooxml.models.ct_outline_pr import CtOutlinePr
from ooxml.models.ct_page_set_up_pr import CtPageSetUpPr

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSheetPr:
    class Meta:
        name = "CT_SheetPr"

    tab_color: CtColor3 | None = field(
        default=None,
        metadata={
            "name": "tabColor",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    outline_pr: CtOutlinePr | None = field(
        default=None,
        metadata={
            "name": "outlinePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    page_set_up_pr: CtPageSetUpPr | None = field(
        default=None,
        metadata={
            "name": "pageSetUpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sync_horizontal: bool = field(
        default=False,
        metadata={
            "name": "syncHorizontal",
            "type": "Attribute",
        },
    )
    sync_vertical: bool = field(
        default=False,
        metadata={
            "name": "syncVertical",
            "type": "Attribute",
        },
    )
    sync_ref: str | None = field(
        default=None,
        metadata={
            "name": "syncRef",
            "type": "Attribute",
        },
    )
    transition_evaluation: bool = field(
        default=False,
        metadata={
            "name": "transitionEvaluation",
            "type": "Attribute",
        },
    )
    transition_entry: bool = field(
        default=False,
        metadata={
            "name": "transitionEntry",
            "type": "Attribute",
        },
    )
    published: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    code_name: str | None = field(
        default=None,
        metadata={
            "name": "codeName",
            "type": "Attribute",
        },
    )
    filter_mode: bool = field(
        default=False,
        metadata={
            "name": "filterMode",
            "type": "Attribute",
        },
    )
    enable_format_conditions_calculation: bool = field(
        default=True,
        metadata={
            "name": "enableFormatConditionsCalculation",
            "type": "Attribute",
        },
    )
