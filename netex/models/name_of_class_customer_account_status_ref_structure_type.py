from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassCustomerAccountStatusRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    CustomerAccountStatus.
    """

    CUSTOMER_ACCOUNT_STATUS = "CustomerAccountStatus"
    TYPE_OF_ENTITY = "TypeOfEntity"
