from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_operator_ref_structure_type import (
    NameOfClassOperatorRefStructureType,
)
from .transport_organisation_ref_structure import (
    TransportOrganisationRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperatorRefStructure(TransportOrganisationRefStructure):
    """
    Type for a reference to an OPERATOR.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OperatorRefStructure
    """

    name_of_ref_class: NameOfClassOperatorRefStructureType = field(
        default=NameOfClassOperatorRefStructureType.OPERATOR,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
