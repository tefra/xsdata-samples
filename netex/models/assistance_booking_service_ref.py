from __future__ import annotations

from dataclasses import dataclass

from .assistance_booking_service_ref_structure import (
    AssistanceBookingServiceRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AssistanceBookingServiceRef(AssistanceBookingServiceRefStructure):
    """
    Reference to an ASSISTANCE BOOKING SERVICE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
