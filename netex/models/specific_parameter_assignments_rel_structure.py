from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .distribution_assignment_ref import DistributionAssignmentRef
from .logical_operation_enumeration import LogicalOperationEnumeration
from .organisation_ref_structure import OrganisationRefStructure
from .point_ref_structure import PointRefStructure
from .validity_parameter_assignment_version_structure import (
    ValidityParameterAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpecificParameterAssignmentsRelStructure(
    ContainmentAggregationStructure
):
    """
    Type for a list of SPECIFIC ACCESS RIGHT PARAMETERs.
    """

    class Meta:
        name = "specificParameterAssignments_RelStructure"

    specific_parameter_assignment: Sequence[SpecificParameterAssignment] = (
        field(
            default_factory=list,
            metadata={
                "name": "SpecificParameterAssignment",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "min_occurs": 1,
            },
        )
    )


@dataclass(kw_only=True)
class SpecificParameterAssignmentVersionStructure(
    ValidityParameterAssignmentVersionStructure
):
    """
    Type for SPECIFIC PARAMETER ASSIGNMENT.

    Attributes:
        access_number: Access number of this specific instance.
        includes_grouping_type: Operator for Grouping Scope Elements.
            Default is OR.
        includes: Assignments logically included in this group. Groups
            are combined according to the Operator.
        distribution_assignment_ref:
        retailing_organization_ref: Organisation that sold product
            instance.
        collection_point_ref: Point at which to collect travel document.
    """

    class Meta:
        name = "SpecificParameterAssignment_VersionStructure"

    access_number: int | None = field(
        default=None,
        metadata={
            "name": "AccessNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    includes_grouping_type: LogicalOperationEnumeration | None = field(
        default=None,
        metadata={
            "name": "IncludesGroupingType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "OR",
        },
    )
    includes: SpecificParameterAssignmentsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    distribution_assignment_ref: DistributionAssignmentRef | None = field(
        default=None,
        metadata={
            "name": "DistributionAssignmentRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    retailing_organization_ref: OrganisationRefStructure | None = field(
        default=None,
        metadata={
            "name": "RetailingOrganizationRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    collection_point_ref: PointRefStructure | None = field(
        default=None,
        metadata={
            "name": "CollectionPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class SpecificParameterAssignment(SpecificParameterAssignmentVersionStructure):
    """
    A VALIDITY PARAMETER ASSIGNMENT specifying practical parameters during
    a TRAVEL SPECIFICATION, within a given fare structure (e.g. the origin
    or destination zone in a zone-counting system).
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
