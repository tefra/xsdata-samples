from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.axis_abbrev import AxisAbbrev
from aixm.models.axis_direction import AxisDirection
from aixm.models.identified_object_type import IdentifiedObjectType
from aixm.models.maximum_value import MaximumValue
from aixm.models.minimum_value import MinimumValue
from aixm.models.range_meaning import RangeMeaning

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CoordinateSystemAxisType(IdentifiedObjectType):
    """
    :ivar axis_abbrev:
    :ivar axis_direction:
    :ivar minimum_value:
    :ivar maximum_value:
    :ivar range_meaning:
    :ivar uom: The uom attribute provides an identifier of the unit of
        measure used for this coordinate system axis. The value of this
        coordinate in a coordinate tuple shall be recorded using this
        unit of measure, whenever those coordinates use a coordinate
        reference system that uses a coordinate system that uses this
        axis.
    """

    axis_abbrev: AxisAbbrev = field(
        metadata={
            "name": "axisAbbrev",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    axis_direction: AxisDirection = field(
        metadata={
            "name": "axisDirection",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    minimum_value: MinimumValue | None = field(
        default=None,
        metadata={
            "name": "minimumValue",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    maximum_value: MaximumValue | None = field(
        default=None,
        metadata={
            "name": "maximumValue",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    range_meaning: RangeMeaning | None = field(
        default=None,
        metadata={
            "name": "rangeMeaning",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    uom: str = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[^: \n\r\t]+|([a-zA-Z][a-zA-Z0-9\-\+\.]*:|\.\./|\./|#).*)$",
        }
    )
