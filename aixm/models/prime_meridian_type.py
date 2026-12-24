from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.greenwich_longitude import GreenwichLongitude
from aixm.models.identified_object_type import IdentifiedObjectType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class PrimeMeridianType(IdentifiedObjectType):
    greenwich_longitude: GreenwichLongitude = field(
        metadata={
            "name": "greenwichLongitude",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
