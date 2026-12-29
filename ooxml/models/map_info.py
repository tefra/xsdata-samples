from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_map_info import CtMapInfo

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class MapInfo(CtMapInfo):
    class Meta:
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
