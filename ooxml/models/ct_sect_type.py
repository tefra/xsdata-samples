from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_section_mark import StSectionMark

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtSectType:
    class Meta:
        name = "CT_SectType"

    val: StSectionMark | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
