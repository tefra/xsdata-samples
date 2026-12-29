from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_empty_3 import CtEmpty3

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
)


@dataclass(kw_only=True)
class Empty(CtEmpty3):
    class Meta:
        name = "empty"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
