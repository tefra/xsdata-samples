from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.component_type import ComponentType
from sdmx_ml.models.metadata_attribute_representation_type import (
    MetadataAttributeRepresentationType,
)

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class MetadataAttributeBaseType(ComponentType):
    """
    MetadataAttributeBaseType is an abstract base type the serves as the
    basis for the MetadataAttributeType.
    """

    concept_identity: str = field(
        metadata={
            "name": "ConceptIdentity",
            "type": "Element",
            "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
            "pattern": r"^(?:.+\.conceptscheme\.Concept=.+)$",
        }
    )
    local_representation: MetadataAttributeRepresentationType | None = field(
        default=None,
        metadata={
            "name": "LocalRepresentation",
            "type": "Element",
            "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
        },
    )
