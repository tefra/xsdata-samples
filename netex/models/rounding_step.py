from __future__ import annotations

from dataclasses import dataclass, field

from .rounding_step_versioned_child_structure import (
    RoundingStepVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoundingStep(RoundingStepVersionedChildStructure):
    """
    A rounding step to use to round a range of values.

    Any value larger than the step key and smaller than the next step key
    should be rounded to this value.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
