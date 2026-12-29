from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .classification_descriptor_version_structure import (
    ClassificationDescriptorVersionStructure,
)
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ClassificationDescriptorsRelStructure(
    StrictContainmentAggregationStructure
):
    """
    Type for a list of POINT OF INTEREST CLASSIFICATION DESCRIPTORs.

    Attributes:
        classification_descriptor: Alternative descriptor for a POINT OF
            INTEREST Classification.
    """

    class Meta:
        name = "classificationDescriptors_RelStructure"

    classification_descriptor: Sequence[
        ClassificationDescriptorVersionStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "ClassificationDescriptor",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
