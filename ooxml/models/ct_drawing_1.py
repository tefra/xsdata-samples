from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_abs_size_anchor import CtAbsSizeAnchor
from ooxml.models.ct_rel_size_anchor import CtRelSizeAnchor

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing"


@dataclass(kw_only=True)
class CtDrawing1:
    class Meta:
        name = "CT_Drawing"

    rel_size_anchor_or_abs_size_anchor: list[
        CtRelSizeAnchor | CtAbsSizeAnchor
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "relSizeAnchor",
                    "type": CtRelSizeAnchor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
                },
                {
                    "name": "absSizeAnchor",
                    "type": CtAbsSizeAnchor,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
                },
            ),
        },
    )
