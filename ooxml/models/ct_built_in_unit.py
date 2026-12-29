from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_built_in_unit import StBuiltInUnit

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtBuiltInUnit:
    class Meta:
        name = "CT_BuiltInUnit"

    val: StBuiltInUnit = field(
        default=StBuiltInUnit.THOUSANDS,
        metadata={
            "type": "Attribute",
        },
    )
