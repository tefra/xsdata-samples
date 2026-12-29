from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .other_deck_space import OtherDeckSpace
from .other_deck_space_ref import OtherDeckSpaceRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OtherDeckSpacesRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of OTHER DECK SPACEs.
    """

    class Meta:
        name = "otherDeckSpaces_RelStructure"

    other_deck_space_ref_or_other_deck_space: Sequence[
        OtherDeckSpaceRef | OtherDeckSpace
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "OtherDeckSpaceRef",
                    "type": OtherDeckSpaceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OtherDeckSpace",
                    "type": OtherDeckSpace,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
