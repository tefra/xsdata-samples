from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .accountable_element_structure import AccountableElementStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccountableElement(AccountableElementStructure):
    """
    A period of a driver's DUTY during which (s)he is continuously working
    without a BREAK.

    PAUSEs during which (the)he remains responsible for the vehicle may be
    included.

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
