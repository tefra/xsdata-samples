from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .assignment_version_structure import AssignmentVersionStructure
from .check_constraint_ref import CheckConstraintRef
from .class_of_use_ref import ClassOfUseRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CheckConstraintDelayVersionStructure(AssignmentVersionStructure):
    """
    Type for a CHECK CONSTRAINT DELAY.

    Attributes:
        check_constraint_ref: Reference to a CHECK CONSTRAINT. Can be
            omitted if given by context.
        class_of_use_ref:
        minimum_likely_delay: Minimum duration needed to pass through
            CHECK CONSTRAINT.
        average_delay: Average duration expected to pass through Check.
        maximum_likely_delay: Maximum duration expected to pass through
            CHECK CONSTRAINT.
    """

    class Meta:
        name = "CheckConstraintDelay_VersionStructure"

    check_constraint_ref: CheckConstraintRef | None = field(
        default=None,
        metadata={
            "name": "CheckConstraintRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    class_of_use_ref: ClassOfUseRef | None = field(
        default=None,
        metadata={
            "name": "ClassOfUseRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_likely_delay: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumLikelyDelay",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    average_delay: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "AverageDelay",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_likely_delay: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumLikelyDelay",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
