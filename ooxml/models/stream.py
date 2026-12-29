from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
)


@dataclass(kw_only=True)
class Stream:
    class Meta:
        name = "stream"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"

    value: bytes = field(
        metadata={
            "format": "base64",
        }
    )
