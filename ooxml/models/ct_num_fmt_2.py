from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_number_format import StNumberFormat

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtNumFmt2:
    class Meta:
        name = "CT_NumFmt"

    val: StNumberFormat = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    format: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
