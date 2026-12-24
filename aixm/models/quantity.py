from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.measure_type import MeasureType
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Quantity(MeasureType):
    """
    An XML attribute uom ("unit of measure") is required, whose value is a
    URI which identifies the definition of a ratio scale or units by which
    the numeric value shall be multiplied, or an interval or position scale
    on which the value occurs.
    """

    class Meta:
        nillable = True
        namespace = "http://www.opengis.net/gml/3.2"

    value: float | None = field(
        metadata={
            "nillable": True,
        }
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"other:\w{2,}",
        },
    )
