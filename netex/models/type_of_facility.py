from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .type_of_facility_version_structure import TypeOfFacilityVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFacility(TypeOfFacilityVersionStructure):
    """
    A classification of FACILITYs expressing their general functionalities
    and local functional characteristics specific to the operator.

    Types of FACILITYs like e.g. throw-away ticket, throw-away ticket unit,
    value card, electronic purse allowing access, public transport credit
    card etc. may be used to define these categories.

    Attributes:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
        id:
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    validity_conditions_or_valid_between: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alternative_texts: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
