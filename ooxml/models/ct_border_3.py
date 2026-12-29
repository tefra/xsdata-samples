from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_border_shadow import StBorderShadow
from ooxml.models.st_border_type import StBorderType

__NAMESPACE__ = "urn:schemas-microsoft-com:office:word"


@dataclass(kw_only=True)
class CtBorder3:
    class Meta:
        name = "CT_Border"

    type_value: StBorderType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    width: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    shadow: StBorderShadow | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
