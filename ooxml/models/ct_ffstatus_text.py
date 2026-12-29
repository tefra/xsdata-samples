from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_info_text_type import StInfoTextType

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFfstatusText:
    class Meta:
        name = "CT_FFStatusText"

    type_value: StInfoTextType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    val: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "max_length": 140,
        },
    )
