from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.aerial_refuelling_anchor import AerialRefuellingAnchor

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AerialRefuellingAnchorPropertyType(AbstractAixmpropertyType):
    aerial_refuelling_anchor: AerialRefuellingAnchor | None = field(
        metadata={
            "name": "AerialRefuellingAnchor",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
