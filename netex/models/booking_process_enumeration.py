from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class BookingProcessEnumeration(StrEnum):
    """
    Allowed values for Booking Process UIC 7037 Code list.

    Attributes:
        PRODUCT_NOT_AVAILABLE: Product is not available.
        PRODUCT_NOT_BOOKABLE: Product cannot be booked.
        BOOKABLE_THROUGH_INTERNATIONAL_SYSTEM: Product can be booked
            online internationally.
        BOOKABLE_THROUGH_NATIONAL_SYSTEM: Product can be booked online
            nationally.
        BOOKABLE_MANUALLLY: Product can only be booked by contacting
            specific authorised retail outlets
        OTHER: Other booking process.
    """

    PRODUCT_NOT_AVAILABLE = "productNotAvailable"
    PRODUCT_NOT_BOOKABLE = "productNotBookable"
    BOOKABLE_THROUGH_INTERNATIONAL_SYSTEM = (
        "bookableThroughInternationalSystem"
    )
    BOOKABLE_THROUGH_NATIONAL_SYSTEM = "bookableThroughNationalSystem"
    BOOKABLE_MANUALLLY = "bookableManuallly"
    OTHER = "other"
