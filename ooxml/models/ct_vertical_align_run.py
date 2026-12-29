from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_vertical_align_run import StVerticalAlignRun

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtVerticalAlignRun:
    class Meta:
        name = "CT_VerticalAlignRun"

    val: StVerticalAlignRun = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
