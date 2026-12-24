from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.boolean_property_type_2 import BooleanPropertyType2
from aixm.models.character_string_property_type import (
    CharacterStringPropertyType,
)
from aixm.models.gm_point_property_type import GmPointPropertyType
from aixm.models.md_grid_spatial_representation_type import (
    MdGridSpatialRepresentationType,
)
from aixm.models.md_pixel_orientation_code_property_type import (
    MdPixelOrientationCodePropertyType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdGeorectifiedType(MdGridSpatialRepresentationType):
    class Meta:
        name = "MD_Georectified_Type"

    check_point_availability: BooleanPropertyType2 = field(
        metadata={
            "name": "checkPointAvailability",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    check_point_description: CharacterStringPropertyType | None = field(
        default=None,
        metadata={
            "name": "checkPointDescription",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    corner_points: list[GmPointPropertyType] = field(
        default_factory=list,
        metadata={
            "name": "cornerPoints",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    center_point: GmPointPropertyType | None = field(
        default=None,
        metadata={
            "name": "centerPoint",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    point_in_pixel: MdPixelOrientationCodePropertyType = field(
        metadata={
            "name": "pointInPixel",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    transformation_dimension_description: (
        CharacterStringPropertyType | None
    ) = field(
        default=None,
        metadata={
            "name": "transformationDimensionDescription",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    transformation_dimension_mapping: list[CharacterStringPropertyType] = (
        field(
            default_factory=list,
            metadata={
                "name": "transformationDimensionMapping",
                "type": "Element",
                "namespace": "http://www.isotc211.org/2005/gmd",
                "max_occurs": 2,
            },
        )
    )
