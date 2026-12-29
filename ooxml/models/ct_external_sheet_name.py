from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtExternalSheetName:
    class Meta:
        name = "CT_ExternalSheetName"

    val: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
