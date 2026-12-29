from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtShowInfoKiosk:
    class Meta:
        name = "CT_ShowInfoKiosk"

    restart: int = field(
        default=300000,
        metadata={
            "type": "Attribute",
        },
    )
