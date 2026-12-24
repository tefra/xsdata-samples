from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_md_content_information_type import (
    AbstractMdContentInformationType,
)
from aixm.models.md_coverage_content_type_code_property_type import (
    MdCoverageContentTypeCodePropertyType,
)
from aixm.models.md_range_dimension_property_type import (
    MdRangeDimensionPropertyType,
)
from aixm.models.record_type_property_type import RecordTypePropertyType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdCoverageDescriptionType(AbstractMdContentInformationType):
    """
    Information about the domain of the raster cell.
    """

    class Meta:
        name = "MD_CoverageDescription_Type"

    attribute_description: RecordTypePropertyType = field(
        metadata={
            "name": "attributeDescription",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    content_type: MdCoverageContentTypeCodePropertyType = field(
        metadata={
            "name": "contentType",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    dimension: list[MdRangeDimensionPropertyType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
