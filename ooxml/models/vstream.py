from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_vstream import CtVstream

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
)


@dataclass(kw_only=True)
class Vstream(CtVstream):
    class Meta:
        name = "vstream"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
