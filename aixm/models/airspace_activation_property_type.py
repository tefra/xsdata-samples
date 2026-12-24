from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.airspace_activation import AirspaceActivation

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceActivationPropertyType(AbstractAixmpropertyType):
    airspace_activation: AirspaceActivation | None = field(
        metadata={
            "name": "AirspaceActivation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
