from __future__ import annotations

from travelport.models.booking_start_port_type_service_input import (
    BookingStartPortTypeServiceInput,
)
from travelport.models.booking_start_port_type_service_output import (
    BookingStartPortTypeServiceOutput,
)

__NAMESPACE__ = "http://www.travelport.com/service/sharedBooking_v52_0"


class BookingStartPortTypeService:
    style = "document"
    location = "http://localhost:8080/kestrel/SharedBookingService"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://localhost:8080/kestrel/SharedBookingService"
    input = BookingStartPortTypeServiceInput
    output = BookingStartPortTypeServiceOutput
