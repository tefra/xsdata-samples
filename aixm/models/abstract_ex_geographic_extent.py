from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_ex_geographic_extent_type import (
    AbstractExGeographicExtentType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class AbstractExGeographicExtent(AbstractExGeographicExtentType):
    class Meta:
        name = "AbstractEX_GeographicExtent"
        namespace = "http://www.isotc211.org/2005/gmd"
