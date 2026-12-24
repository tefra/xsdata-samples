from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.aircraft_characteristic import AircraftCharacteristic

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AircraftCharacteristicPropertyType(AbstractAixmpropertyType):
    aircraft_characteristic: AircraftCharacteristic | None = field(
        metadata={
            "name": "AircraftCharacteristic",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
