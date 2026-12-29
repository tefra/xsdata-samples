from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_horizontal_anchor import StHorizontalAnchor
from ooxml.models.st_vertical_anchor import StVerticalAnchor
from ooxml.models.st_wrap_side import StWrapSide
from ooxml.models.st_wrap_type import StWrapType

__NAMESPACE__ = "urn:schemas-microsoft-com:office:word"


@dataclass(kw_only=True)
class CtWrap:
    class Meta:
        name = "CT_Wrap"

    type_value: StWrapType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    side: StWrapSide | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    anchorx: StHorizontalAnchor | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    anchory: StVerticalAnchor | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
