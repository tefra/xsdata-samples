from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_em import StEm

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtEm:
    class Meta:
        name = "CT_Em"

    val: StEm = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
