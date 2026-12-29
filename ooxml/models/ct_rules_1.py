from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_numeric_rule import CtNumericRule

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtRules1:
    class Meta:
        name = "CT_Rules"

    rule: list[CtNumericRule] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
