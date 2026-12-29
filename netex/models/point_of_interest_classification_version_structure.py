from __future__ import annotations

from dataclasses import dataclass, field

from .classification_descriptors_rel_structure import (
    ClassificationDescriptorsRelStructure,
)
from .type_of_value_version_structure import TypeOfValueVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestClassificationVersionStructure(
    TypeOfValueVersionStructure
):
    """
    Type for Classification of a POINT OF INTEREST.

    Attributes:
        alternative_descriptors: Alternative descriptors.
    """

    class Meta:
        name = "PointOfInterestClassification_VersionStructure"

    alternative_descriptors: ClassificationDescriptorsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "alternativeDescriptors",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
