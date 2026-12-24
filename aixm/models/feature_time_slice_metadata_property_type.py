from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_metadata_property_type import (
    AbstractMetadataPropertyType,
)
from aixm.models.md_metadata_type import MdMetadata

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FeatureTimeSliceMetadataPropertyType(AbstractMetadataPropertyType):
    md_metadata: MdMetadata | None = field(
        default=None,
        metadata={
            "name": "MD_Metadata",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
