from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.space_value import SpaceValue

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtText1:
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
