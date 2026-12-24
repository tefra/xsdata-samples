from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.direct_flight_class import DirectFlightClass

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DirectFlightClassPropertyType(AbstractAixmpropertyType):
    direct_flight_class: DirectFlightClass = field(
        metadata={
            "name": "DirectFlightClass",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
