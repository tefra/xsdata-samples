from __future__ import annotations

from dataclasses import dataclass

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
)


@dataclass(kw_only=True)
class CtEmpty3:
    class Meta:
        name = "CT_Empty"
