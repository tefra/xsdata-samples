from __future__ import annotations

from dataclasses import dataclass

from aixm.models.multiplicity_range_type import MultiplicityRangeType

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class MultiplicityRange(MultiplicityRangeType):
    class Meta:
        namespace = "http://www.isotc211.org/2005/gco"
