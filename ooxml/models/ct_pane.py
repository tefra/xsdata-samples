from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_pane import StPane
from ooxml.models.st_pane_state import StPaneState

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPane:
    class Meta:
        name = "CT_Pane"

    x_split: float = field(
        default=0.0,
        metadata={
            "name": "xSplit",
            "type": "Attribute",
        },
    )
    y_split: float = field(
        default=0.0,
        metadata={
            "name": "ySplit",
            "type": "Attribute",
        },
    )
    top_left_cell: str | None = field(
        default=None,
        metadata={
            "name": "topLeftCell",
            "type": "Attribute",
        },
    )
    active_pane: StPane = field(
        default=StPane.TOP_LEFT,
        metadata={
            "name": "activePane",
            "type": "Attribute",
        },
    )
    state: StPaneState = field(
        default=StPaneState.SPLIT,
        metadata={
            "type": "Attribute",
        },
    )
