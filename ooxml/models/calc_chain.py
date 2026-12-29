from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_calc_chain import CtCalcChain

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CalcChain(CtCalcChain):
    class Meta:
        name = "calcChain"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
