from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_range_dimension_type import MdRangeDimensionType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdRangeDimension(MdRangeDimensionType):
    class Meta:
        name = "MD_RangeDimension"
        namespace = "http://www.isotc211.org/2005/gmd"
