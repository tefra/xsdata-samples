from __future__ import annotations

from travelport.models.hotel_media_links_service_port_type_service_input import (
    HotelMediaLinksServicePortTypeServiceInput,
)
from travelport.models.hotel_media_links_service_port_type_service_output import (
    HotelMediaLinksServicePortTypeServiceOutput,
)

__NAMESPACE__ = "http://www.travelport.com/service/hotel_v52_0"


class HotelMediaLinksServicePortTypeService:
    style = "document"
    location = "http://localhost:8080/kestrel/HotelService"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://localhost:8080/kestrel/HotelService"
    input = HotelMediaLinksServicePortTypeServiceInput
    output = HotelMediaLinksServicePortTypeServiceOutput
