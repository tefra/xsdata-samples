from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_scenario import CtScenario

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtScenarios:
    class Meta:
        name = "CT_Scenarios"

    scenario: list[CtScenario] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    current: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    show: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sqref: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
