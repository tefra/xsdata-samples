from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_absolute_anchor import CtAbsoluteAnchor
from ooxml.models.ct_one_cell_anchor import CtOneCellAnchor
from ooxml.models.ct_two_cell_anchor import CtTwoCellAnchor

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
)


@dataclass(kw_only=True)
class CtDrawing2:
    class Meta:
        name = "CT_Drawing"

    two_cell_anchor_or_one_cell_anchor_or_absolute_anchor: list[
        CtTwoCellAnchor | CtOneCellAnchor | CtAbsoluteAnchor
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "twoCellAnchor",
                    "type": CtTwoCellAnchor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
                },
                {
                    "name": "oneCellAnchor",
                    "type": CtOneCellAnchor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
                },
                {
                    "name": "absoluteAnchor",
                    "type": CtAbsoluteAnchor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
                },
            ),
        },
    )
