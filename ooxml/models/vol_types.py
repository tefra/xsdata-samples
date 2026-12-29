from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_vol_types import CtVolTypes

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class VolTypes(CtVolTypes):
    class Meta:
        name = "volTypes"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
