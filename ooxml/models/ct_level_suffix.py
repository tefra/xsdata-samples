from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_level_suffix import StLevelSuffix

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtLevelSuffix:
    class Meta:
        name = "CT_LevelSuffix"

    val: StLevelSuffix = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
