from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSecurityListingRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    SecurityListing.
    """

    CUSTOMER_ACCOUNT_SECURITY_LISTING = "CustomerAccountSecurityListing"
    CUSTOMER_SECURITY_LISTING = "CustomerSecurityListing"
    FARE_CONTRACT_SECURITY_LISTING = "FareContractSecurityListing"
    MEDIUM_ACCESS_DEVICE_SECURITY_LISTING = "MediumAccessDeviceSecurityListing"
    RETAIL_DEVICE_SECURITY_LISTING = "RetailDeviceSecurityListing"
    TRAVEL_DOCUMENT_SECURITY_LISTING = "TravelDocumentSecurityListing"
