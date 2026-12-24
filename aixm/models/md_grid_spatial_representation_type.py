from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_md_spatial_representation_type import (
    AbstractMdSpatialRepresentationType,
)
from aixm.models.boolean_property_type_2 import BooleanPropertyType2
from aixm.models.integer_property_type import IntegerPropertyType
from aixm.models.md_cell_geometry_code_property_type import (
    MdCellGeometryCodePropertyType,
)
from aixm.models.md_dimension_property_type import MdDimensionPropertyType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdGridSpatialRepresentationType(AbstractMdSpatialRepresentationType):
    """
    Types and numbers of raster spatial objects in the dataset.
    """

    class Meta:
        name = "MD_GridSpatialRepresentation_Type"

    number_of_dimensions: IntegerPropertyType = field(
        metadata={
            "name": "numberOfDimensions",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    axis_dimension_properties: list[MdDimensionPropertyType] = field(
        default_factory=list,
        metadata={
            "name": "axisDimensionProperties",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    cell_geometry: MdCellGeometryCodePropertyType = field(
        metadata={
            "name": "cellGeometry",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    transformation_parameter_availability: BooleanPropertyType2 = field(
        metadata={
            "name": "transformationParameterAvailability",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
