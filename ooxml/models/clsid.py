from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
)


@dataclass(kw_only=True)
class Clsid:
    class Meta:
        name = "clsid"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"

    value: str = field(
        metadata={
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        }
    )
