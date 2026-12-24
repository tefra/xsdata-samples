from __future__ import annotations

from dataclasses import dataclass

from aixm.models.measure_type import MeasureType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Value(MeasureType):
    """
    gml:value is a numeric value of an operation parameter, with its
    associated unit of measure.
    """

    class Meta:
        name = "value"
        namespace = "http://www.opengis.net/gml/3.2"
