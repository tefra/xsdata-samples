from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTransformEffect:
    class Meta:
        name = "CT_TransformEffect"

    sx: int | str = field(
        default="100%",
        metadata={
            "type": "Attribute",
        },
    )
    sy: int | str = field(
        default="100%",
        metadata={
            "type": "Attribute",
        },
    )
    kx: int = field(
        default=0,
        metadata={
            "type": "Attribute",
            "min_exclusive": -5400000,
            "max_exclusive": 5400000,
        },
    )
    ky: int = field(
        default=0,
        metadata={
            "type": "Attribute",
            "min_exclusive": -5400000,
            "max_exclusive": 5400000,
        },
    )
    tx: int | str = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    ty: int | str = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
