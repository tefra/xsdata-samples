from __future__ import annotations

from dataclasses import dataclass, field

from .infrastructure_link_restriction_ref_structure import (
    InfrastructureLinkRestrictionRefStructure,
)
from .name_of_class_restricted_manoeuvre_ref_structure_type import (
    NameOfClassRestrictedManoeuvreRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RestrictedManoeuvreRefStructure(
    InfrastructureLinkRestrictionRefStructure
):
    """
    Type for Reference to a MEETING RESTRICTION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RestrictedManoeuvreRefStructure
    """

    name_of_ref_class: NameOfClassRestrictedManoeuvreRefStructureType = field(
        default=NameOfClassRestrictedManoeuvreRefStructureType.RESTRICTED_MANOEUVRE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
