from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.space_value import SpaceValue

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtText2:
    class Meta:
        name = "CT_Text"

    value: str = field()
    space: SpaceValue | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
