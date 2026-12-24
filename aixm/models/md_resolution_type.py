from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.distance_property_type import DistancePropertyType
from aixm.models.md_representative_fraction_property_type import (
    MdRepresentativeFractionPropertyType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdResolutionType:
    class Meta:
        name = "MD_Resolution_Type"

    equivalent_scale_or_distance: (
        MdRepresentativeFractionPropertyType | DistancePropertyType | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "equivalentScale",
                    "type": MdRepresentativeFractionPropertyType,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "distance",
                    "type": DistancePropertyType,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
            ),
        },
    )
