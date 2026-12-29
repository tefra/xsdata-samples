from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_doc_grid import StDocGrid

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocGrid:
    class Meta:
        name = "CT_DocGrid"

    type_value: StDocGrid | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    line_pitch: int | None = field(
        default=None,
        metadata={
            "name": "linePitch",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    char_space: int | None = field(
        default=None,
        metadata={
            "name": "charSpace",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
