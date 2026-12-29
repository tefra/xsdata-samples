from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassThirdPartyProductRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ThirdPartyProduct.
    """

    THIRD_PARTY_PRODUCT = "ThirdPartyProduct"
