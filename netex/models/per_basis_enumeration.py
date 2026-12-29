from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class PerBasisEnumeration(StrEnum):
    """
    Allowed values for Per Basis.
    """

    PER_OFFER = "perOffer"
    PER_PERSON = "perPerson"
