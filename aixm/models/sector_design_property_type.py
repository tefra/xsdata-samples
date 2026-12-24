from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.sector_design import SectorDesign

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SectorDesignPropertyType(AbstractAixmpropertyType):
    sector_design: SectorDesign | None = field(
        metadata={
            "name": "SectorDesign",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
