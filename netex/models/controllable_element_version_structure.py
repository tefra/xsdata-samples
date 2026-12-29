from __future__ import annotations

from dataclasses import dataclass, field

from .access_right_parameter_assignments_rel_structure import (
    AccessRightParameterAssignmentsRelStructure,
)
from .controllable_element_prices_rel_structure import (
    ControllableElementPricesRelStructure,
)
from .controllable_elements_in_sequence_rel_structure import (
    ControllableElementsInSequenceRelStructure,
)
from .priceable_object_version_structure import PriceableObjectVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ControllableElementVersionStructure(PriceableObjectVersionStructure):
    """
    Type for CONTROLLABLE ELEMENT.

    Attributes:
        access_right_parameter_assignments: ACCESS RIGHT PARAMETER
            ASSIGNMENTs associated with VALIDABLE ELEMENT.
        controllable_elements_in_sequence: VALIDITY PARAMETER
            ASSIGNMENTs associated with VALIDABLE. ELEMENT.
        prices: PRICEs for CONTROLLABLE ELEMENT.
    """

    class Meta:
        name = "ControllableElement_VersionStructure"

    access_right_parameter_assignments: (
        AccessRightParameterAssignmentsRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "accessRightParameterAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    controllable_elements_in_sequence: (
        ControllableElementsInSequenceRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "controllableElementsInSequence",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    prices: ControllableElementPricesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
