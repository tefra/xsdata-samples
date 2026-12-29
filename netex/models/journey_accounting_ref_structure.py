from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_ref_structure import AssignmentRefStructure
from .name_of_class_journey_accounting_ref_structure_type import (
    NameOfClassJourneyAccountingRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyAccountingRefStructure(AssignmentRefStructure):
    """
    Type for a reference to a JOURNEY ACCOUNTING.

    Attributes:
        name_of_ref_class: Automatic reference class for
            JourneyAccountingRefStructure
    """

    name_of_ref_class: NameOfClassJourneyAccountingRefStructureType = field(
        default=NameOfClassJourneyAccountingRefStructureType.JOURNEY_ACCOUNTING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
