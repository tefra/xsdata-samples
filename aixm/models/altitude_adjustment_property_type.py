from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.altitude_adjustment import AltitudeAdjustment

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AltitudeAdjustmentPropertyType(AbstractAixmpropertyType):
    altitude_adjustment: AltitudeAdjustment | None = field(
        metadata={
            "name": "AltitudeAdjustment",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
