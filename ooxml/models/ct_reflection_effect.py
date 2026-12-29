from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_rect_alignment import StRectAlignment

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtReflectionEffect:
    class Meta:
        name = "CT_ReflectionEffect"

    blur_rad: int = field(
        default=0,
        metadata={
            "name": "blurRad",
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 27273042316900,
        },
    )
    st_a: int | str = field(
        default="100%",
        metadata={
            "name": "stA",
            "type": "Attribute",
        },
    )
    st_pos: int | str = field(
        default="0%",
        metadata={
            "name": "stPos",
            "type": "Attribute",
        },
    )
    end_a: int | str = field(
        default="0%",
        metadata={
            "name": "endA",
            "type": "Attribute",
        },
    )
    end_pos: int | str = field(
        default="100%",
        metadata={
            "name": "endPos",
            "type": "Attribute",
        },
    )
    dist: int = field(
        default=0,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 27273042316900,
        },
    )
    dir: int = field(
        default=0,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_exclusive": 21600000,
        },
    )
    fade_dir: int = field(
        default=5400000,
        metadata={
            "name": "fadeDir",
            "type": "Attribute",
            "min_inclusive": 0,
            "max_exclusive": 21600000,
        },
    )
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
    algn: StRectAlignment = field(
        default=StRectAlignment.B,
        metadata={
            "type": "Attribute",
        },
    )
    rot_with_shape: bool = field(
        default=True,
        metadata={
            "name": "rotWithShape",
            "type": "Attribute",
        },
    )
