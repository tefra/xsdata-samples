from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import ForwardRef

from .containment_aggregation_structure import ContainmentAggregationStructure
from .logical_operation_enumeration import LogicalOperationEnumeration
from .validity_parameter_assignment_version_structure import (
    ValidityParameterAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GenericParameterAssignmentsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of FARE ACCESS RIGHT PARAMETERs.
    """

    class Meta:
        name = "genericParameterAssignments_RelStructure"

    generic_parameter_assignment_or_generic_parameter_assignment_in_context: Sequence[
        GenericParameterAssignment | GenericParameterAssignmentInContext
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "GenericParameterAssignment",
                    "type": ForwardRef("GenericParameterAssignment"),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "GenericParameterAssignmentInContext",
                    "type": ForwardRef("GenericParameterAssignmentInContext"),
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class GenericParameterAssignmentVersionStructure(
    ValidityParameterAssignmentVersionStructure
):
    """
    Type for Generic PARAMETER ASSIGNMENT.

    Attributes:
        includes_grouping_type: Operator for Grouping Scope Elements.
            Default is OR.
        includes: Assignments logically included in this group. Groups
            are combined according to the Operator.
    """

    class Meta:
        name = "GenericParameterAssignment_VersionStructure"

    includes_grouping_type: LogicalOperationEnumeration | None = field(
        default=None,
        metadata={
            "name": "IncludesGroupingType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "OR",
        },
    )
    includes: GenericParameterAssignmentsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class GenericParameterAssignment(GenericParameterAssignmentVersionStructure):
    """
    A VALIDITY PARAMETER ASSIGNMENT specifying practical parameters during
    a TRAVEL GenericATION, within a given fare structure (e.g. the origin
    or destination zone in a zone-counting system).
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GenericParameterAssignmentInContext(
    GenericParameterAssignmentVersionStructure
):
    """
    Optimisation: Can be used without id constraintA VALIDITY PARAMETER
    ASSIGNMENT specifying practical parameters during a TRAVEL
    GenericATION, within a given fare structure (e.g. the origin or
    destination zone in a zone-counting system).
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
