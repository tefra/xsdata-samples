from __future__ import annotations

from dataclasses import dataclass

from .train_component_label_assignment_ref_structure import (
    TrainComponentLabelAssignmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainComponentLabelAssignmentRef(
    TrainComponentLabelAssignmentRefStructure
):
    """
    Reference to a TRAIN COMPONENT NUMBER ASSIGNMENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
