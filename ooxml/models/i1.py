from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
)


@dataclass(kw_only=True)
class I1:
    class Meta:
        name = "i1"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"

    value: int = field()
