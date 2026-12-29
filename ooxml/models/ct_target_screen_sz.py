from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_target_screen_sz import StTargetScreenSz

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTargetScreenSz:
    class Meta:
        name = "CT_TargetScreenSz"

    val: StTargetScreenSz = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
