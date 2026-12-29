from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_multi_level_type import StMultiLevelType

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtMultiLevelType:
    class Meta:
        name = "CT_MultiLevelType"

    val: StMultiLevelType = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
