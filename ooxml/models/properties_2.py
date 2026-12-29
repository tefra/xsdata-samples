from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_properties_2 import CtProperties2

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
)


@dataclass(kw_only=True)
class Properties2(CtProperties2):
    class Meta:
        name = "Properties"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
