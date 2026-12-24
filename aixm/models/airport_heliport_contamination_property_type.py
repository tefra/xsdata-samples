from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.airport_heliport_contamination import (
    AirportHeliportContamination,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportHeliportContaminationPropertyType(AbstractAixmpropertyType):
    airport_heliport_contamination: AirportHeliportContamination | None = (
        field(
            metadata={
                "name": "AirportHeliportContamination",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            }
        )
    )
