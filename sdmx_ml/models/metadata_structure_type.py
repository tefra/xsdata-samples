from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.metadata_structure_components import (
    MetadataStructureComponents,
)
from sdmx_ml.models.structure_type_abstract import StructureTypeAbstract

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class MetadataStructureType(StructureTypeAbstract):
    """
    MetadataStructureType is used to describe a metadata structure
    definition, which is defined as a collection of metadata concepts,
    their structure and usage when used to collect or disseminate reference
    metadata.
    """

    metadata_structure_components_or_data_structure_components: (
        MetadataStructureComponents | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "MetadataStructureComponents",
                    "type": MetadataStructureComponents,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
