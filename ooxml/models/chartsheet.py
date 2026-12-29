from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_chartsheet import CtChartsheet

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class Chartsheet(CtChartsheet):
    class Meta:
        name = "chartsheet"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
