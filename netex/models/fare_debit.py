from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .fare_debit_version_structure import FareDebitVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareDebit(FareDebitVersionStructure):
    """
    A LOG ENTRY recording data about a debiting action relating to a fare
    or use of a fare.

    Attributes:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
        id: Identifier of ENTITY.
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
