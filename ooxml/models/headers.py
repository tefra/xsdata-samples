from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_revision_headers import CtRevisionHeaders

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class Headers(CtRevisionHeaders):
    class Meta:
        name = "headers"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
