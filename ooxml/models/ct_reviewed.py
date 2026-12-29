from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtReviewed:
    class Meta:
        name = "CT_Reviewed"

    r_id: int = field(
        metadata={
            "name": "rId",
            "type": "Attribute",
        }
    )
