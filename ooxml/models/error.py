from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
)


@dataclass(kw_only=True)
class Error:
    class Meta:
        name = "error"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"

    value: str = field(
        metadata={
            "pattern": r"^(?:[\t\n\r ]*0x[0-9A-Za-z]{8}[\t\n\r ]*)$",
        }
    )
