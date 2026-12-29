from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_edn_pos import StEdnPos

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtEdnPos:
    class Meta:
        name = "CT_EdnPos"

    val: StEdnPos = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
