from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .related_organisation import RelatedOrganisation

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RelatedOrganisationsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of RELATED ORGANISATIONs.
    """

    class Meta:
        name = "relatedOrganisations_RelStructure"

    related_organisation: Sequence[RelatedOrganisation] = field(
        default_factory=list,
        metadata={
            "name": "RelatedOrganisation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
