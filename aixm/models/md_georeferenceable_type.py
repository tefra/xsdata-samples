from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.boolean_property_type_2 import BooleanPropertyType2
from aixm.models.character_string_property_type import (
    CharacterStringPropertyType,
)
from aixm.models.md_grid_spatial_representation_type import (
    MdGridSpatialRepresentationType,
)
from aixm.models.md_identifier_type import CiCitationPropertyType
from aixm.models.record_property_type import RecordPropertyType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdGeoreferenceableType(MdGridSpatialRepresentationType):
    class Meta:
        name = "MD_Georeferenceable_Type"

    control_point_availability: BooleanPropertyType2 = field(
        metadata={
            "name": "controlPointAvailability",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    orientation_parameter_availability: BooleanPropertyType2 = field(
        metadata={
            "name": "orientationParameterAvailability",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    orientation_parameter_description: CharacterStringPropertyType | None = (
        field(
            default=None,
            metadata={
                "name": "orientationParameterDescription",
                "type": "Element",
                "namespace": "http://www.isotc211.org/2005/gmd",
            },
        )
    )
    georeferenced_parameters: RecordPropertyType = field(
        metadata={
            "name": "georeferencedParameters",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    parameter_citation: list[CiCitationPropertyType] = field(
        default_factory=list,
        metadata={
            "name": "parameterCitation",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
