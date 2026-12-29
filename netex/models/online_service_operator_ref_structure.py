from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_online_service_operator_ref_structure_type import (
    NameOfClassOnlineServiceOperatorRefStructureType,
)
from .organisation_ref_structure import OrganisationRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OnlineServiceOperatorRefStructure(OrganisationRefStructure):
    """
    Type for a reference to an ONLINE SERVICE OPERATOR.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OnlineServiceOperatorRefStructure
    """

    name_of_ref_class: NameOfClassOnlineServiceOperatorRefStructureType = field(
        default=NameOfClassOnlineServiceOperatorRefStructureType.ONLINE_SERVICE_OPERATOR,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
