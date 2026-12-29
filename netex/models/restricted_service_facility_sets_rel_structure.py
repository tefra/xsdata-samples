from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .restricted_service_facility_set import RestrictedServiceFacilitySet
from .restricted_service_facility_set_ref import (
    RestrictedServiceFacilitySetRef,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RestrictedServiceFacilitySetsRelStructure(
    ContainmentAggregationStructure
):
    """
    SERVICE FACILITY SETs associated with entity.
    """

    class Meta:
        name = "restrictedServiceFacilitySets_RelStructure"

    restricted_service_facility_set_ref_or_restricted_service_facility_set: Sequence[
        RestrictedServiceFacilitySetRef | RestrictedServiceFacilitySet
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "RestrictedServiceFacilitySetRef",
                    "type": RestrictedServiceFacilitySetRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "RestrictedServiceFacilitySet",
                    "type": RestrictedServiceFacilitySet,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
