from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.airspace_volume import AirspaceVolume

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceVolumePropertyType(AbstractAixmpropertyType):
    airspace_volume: AirspaceVolume | None = field(
        metadata={
            "name": "AirspaceVolume",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
