from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_properties_1 import CtProperties1

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/custom-properties"
)


@dataclass(kw_only=True)
class Properties1(CtProperties1):
    class Meta:
        name = "Properties"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/custom-properties"
