from __future__ import annotations

from dataclasses import dataclass

from aixm.models.measure_type import MeasureType

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class Measure1(MeasureType):
    class Meta:
        name = "Measure"
        namespace = "http://www.isotc211.org/2005/gco"
