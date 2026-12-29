from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_border_1 import CtBorder1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPageBorder(CtBorder1):
    class Meta:
        name = "CT_PageBorder"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
