from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
)


@dataclass(kw_only=True)
class Cy:
    class Meta:
        name = "cy"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"

    value: str = field(
        metadata={
            "pattern": r"^(?:[\t\n\r ]*[0-9]*\.[0-9]{4}[\t\n\r ]*)$",
        }
    )
