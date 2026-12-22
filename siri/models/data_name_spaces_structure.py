from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DataNameSpacesStructure:
    """
    Name spaces.

    :ivar stop_point_name_space: Name space for STOP POINTs.
    :ivar line_name_space: Name space for LINE names and DIRECTIONss.
    :ivar product_category_name_space: Name space for Product
        Categories.
    :ivar service_feature_name_space: Name space for service features.
    :ivar vehicle_feature_name_space: Name space for VEHICLE features.
    """

    stop_point_name_space: str | None = field(
        default=None,
        metadata={
            "name": "StopPointNameSpace",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_name_space: str | None = field(
        default=None,
        metadata={
            "name": "LineNameSpace",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    product_category_name_space: str | None = field(
        default=None,
        metadata={
            "name": "ProductCategoryNameSpace",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    service_feature_name_space: str | None = field(
        default=None,
        metadata={
            "name": "ServiceFeatureNameSpace",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_feature_name_space: str | None = field(
        default=None,
        metadata={
            "name": "VehicleFeatureNameSpace",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
