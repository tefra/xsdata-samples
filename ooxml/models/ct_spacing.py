from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_line_spacing_rule import StLineSpacingRule
from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtSpacing:
    class Meta:
        name = "CT_Spacing"

    before: int | str = field(
        default=0,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    before_lines: int = field(
        default=0,
        metadata={
            "name": "beforeLines",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    before_autospacing: bool | StOnOff1 = field(
        default=StOnOff1.OFF,
        metadata={
            "name": "beforeAutospacing",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    after: int | str = field(
        default=0,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    after_lines: int = field(
        default=0,
        metadata={
            "name": "afterLines",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    after_autospacing: bool | StOnOff1 = field(
        default=StOnOff1.OFF,
        metadata={
            "name": "afterAutospacing",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    line: int | str = field(
        default=0,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    line_rule: StLineSpacingRule = field(
        default=StLineSpacingRule.AUTO,
        metadata={
            "name": "lineRule",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
