from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.aircraft_stand_contamination import AircraftStandContamination

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AircraftStandContaminationPropertyType(AbstractAixmpropertyType):
    aircraft_stand_contamination: AircraftStandContamination | None = field(
        metadata={
            "name": "AircraftStandContamination",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
