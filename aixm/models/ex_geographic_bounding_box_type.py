from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_ex_geographic_extent_type import (
    AbstractExGeographicExtentType,
)
from aixm.models.decimal_property_type import DecimalPropertyType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class ExGeographicBoundingBoxType(AbstractExGeographicExtentType):
    """
    Geographic area of the entire dataset referenced to WGS 84.
    """

    class Meta:
        name = "EX_GeographicBoundingBox_Type"

    west_bound_longitude: DecimalPropertyType = field(
        metadata={
            "name": "westBoundLongitude",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    east_bound_longitude: DecimalPropertyType = field(
        metadata={
            "name": "eastBoundLongitude",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    south_bound_latitude: DecimalPropertyType = field(
        metadata={
            "name": "southBoundLatitude",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    north_bound_latitude: DecimalPropertyType = field(
        metadata={
            "name": "northBoundLatitude",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
