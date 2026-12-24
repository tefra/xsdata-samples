from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.flight_characteristic import FlightCharacteristic

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightCharacteristicPropertyType(AbstractAixmpropertyType):
    flight_characteristic: FlightCharacteristic | None = field(
        metadata={
            "name": "FlightCharacteristic",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
