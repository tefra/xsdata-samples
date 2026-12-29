from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .deck_path_junction_ref import DeckPathJunctionRef
from .generic_path_junction_ref import GenericPathJunctionRef
from .path_junction_ref import PathJunctionRef
from .site_path_junction_ref import SitePathJunctionRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeneralPathJunctionRefsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of PATH JUNCTIONs.
    """

    class Meta:
        name = "GeneralPathJunctionRefs_RelStructure"

    generic_path_junction_ref: Sequence[
        DeckPathJunctionRef
        | PathJunctionRef
        | SitePathJunctionRef
        | GenericPathJunctionRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DeckPathJunctionRef",
                    "type": DeckPathJunctionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PathJunctionRef",
                    "type": PathJunctionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SitePathJunctionRef",
                    "type": SitePathJunctionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "GenericPathJunctionRef",
                    "type": GenericPathJunctionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
