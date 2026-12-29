from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_calc_mode import StCalcMode
from ooxml.models.st_ref_mode import StRefMode

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCalcPr:
    class Meta:
        name = "CT_CalcPr"

    calc_id: int | None = field(
        default=None,
        metadata={
            "name": "calcId",
            "type": "Attribute",
        },
    )
    calc_mode: StCalcMode = field(
        default=StCalcMode.AUTO,
        metadata={
            "name": "calcMode",
            "type": "Attribute",
        },
    )
    full_calc_on_load: bool = field(
        default=False,
        metadata={
            "name": "fullCalcOnLoad",
            "type": "Attribute",
        },
    )
    ref_mode: StRefMode = field(
        default=StRefMode.A1,
        metadata={
            "name": "refMode",
            "type": "Attribute",
        },
    )
    iterate: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    iterate_count: int = field(
        default=100,
        metadata={
            "name": "iterateCount",
            "type": "Attribute",
        },
    )
    iterate_delta: float = field(
        default=0.001,
        metadata={
            "name": "iterateDelta",
            "type": "Attribute",
        },
    )
    full_precision: bool = field(
        default=True,
        metadata={
            "name": "fullPrecision",
            "type": "Attribute",
        },
    )
    calc_completed: bool = field(
        default=True,
        metadata={
            "name": "calcCompleted",
            "type": "Attribute",
        },
    )
    calc_on_save: bool = field(
        default=True,
        metadata={
            "name": "calcOnSave",
            "type": "Attribute",
        },
    )
    concurrent_calc: bool = field(
        default=True,
        metadata={
            "name": "concurrentCalc",
            "type": "Attribute",
        },
    )
    concurrent_manual_count: int | None = field(
        default=None,
        metadata={
            "name": "concurrentManualCount",
            "type": "Attribute",
        },
    )
    force_full_calc: bool | None = field(
        default=None,
        metadata={
            "name": "forceFullCalc",
            "type": "Attribute",
        },
    )
