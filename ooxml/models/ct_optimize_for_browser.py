from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_on_off_2 import CtOnOff2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtOptimizeForBrowser(CtOnOff2):
    class Meta:
        name = "CT_OptimizeForBrowser"

    target: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
