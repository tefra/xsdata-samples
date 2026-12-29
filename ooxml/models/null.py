from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_null import CtNull

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
)


@dataclass(kw_only=True)
class Null(CtNull):
    class Meta:
        name = "null"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
