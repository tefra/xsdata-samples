from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.airport_heliport_usage import AirportHeliportUsage

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportHeliportUsagePropertyType(AbstractAixmpropertyType):
    airport_heliport_usage: AirportHeliportUsage | None = field(
        metadata={
            "name": "AirportHeliportUsage",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
