from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString
from .type_of_driver_permit_ref import TypeOfDriverPermitRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AcceptedDriverPermitsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of ACCEPTED DRIVER PERMITs.
    """

    class Meta:
        name = "acceptedDriverPermits_RelStructure"

    accepted_driver_permit: Sequence[AcceptedDriverPermit] = field(
        default_factory=list,
        metadata={
            "name": "AcceptedDriverPermit",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class AcceptedDriverPermitVersionStructure(DataManagedObjectStructure):
    """
    Type for an ACCEPTED DRIVER PERMIT.

    Attributes:
        name: Name of ACCEPTED DRIVER PERMIT.
        type_of_driver_permit_ref:
        accepted_driver_permits: Types of Driver Licence that are
            accepted for Simple Vehicle Type. +v2.0
    """

    class Meta:
        name = "AcceptedDriverPermit_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_driver_permit_ref: TypeOfDriverPermitRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfDriverPermitRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    accepted_driver_permits: AcceptedDriverPermitsRelStructure | None = field(
        default=None,
        metadata={
            "name": "acceptedDriverPermits",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class AcceptedDriverPermit(AcceptedDriverPermitVersionStructure):
    """
    Accepted TYPE OF DRIVER PERMIT for a given SIMPLE VEHICLE TYPE. +v2.0.

    Attributes:
        id: Identifier of ACCEPTED DRIVER PERMIT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
