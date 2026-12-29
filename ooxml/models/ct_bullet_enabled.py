from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtBulletEnabled:
    class Meta:
        name = "CT_BulletEnabled"

    val: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
