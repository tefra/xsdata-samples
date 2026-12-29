from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_height_rule import StHeightRule

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtHeight:
    class Meta:
        name = "CT_Height"

    val: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    h_rule: StHeightRule | None = field(
        default=None,
        metadata={
            "name": "hRule",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
