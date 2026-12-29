from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_sst import CtSst

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class Sst(CtSst):
    class Meta:
        name = "sst"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
