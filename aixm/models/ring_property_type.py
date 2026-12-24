from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.curve_property_type_1 import Ring

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class RingPropertyType:
    """
    A property with the content model of gml:RingPropertyType encapsulates
    a ring to represent a component of a surface boundary.
    """

    ring: Ring = field(
        metadata={
            "name": "Ring",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
