from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.identified_object_type import IdentifiedObjectType
from aixm.models.second_defining_parameter_2 import SecondDefiningParameter2
from aixm.models.semi_major_axis import SemiMajorAxis

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class EllipsoidType(IdentifiedObjectType):
    semi_major_axis: SemiMajorAxis = field(
        metadata={
            "name": "semiMajorAxis",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    second_defining_parameter: SecondDefiningParameter2 = field(
        metadata={
            "name": "secondDefiningParameter",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
