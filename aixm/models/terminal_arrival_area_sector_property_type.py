from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.terminal_arrival_area_sector import TerminalArrivalAreaSector

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TerminalArrivalAreaSectorPropertyType(AbstractAixmpropertyType):
    terminal_arrival_area_sector: TerminalArrivalAreaSector | None = field(
        metadata={
            "name": "TerminalArrivalAreaSector",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
