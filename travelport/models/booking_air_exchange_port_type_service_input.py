from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.booking_air_exchange_req import BookingAirExchangeReq
from travelport.models.session_context import SessionContext

__NAMESPACE__ = "http://www.travelport.com/service/sharedBooking_v52_0"


@dataclass(kw_only=True)
class BookingAirExchangePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: BookingAirExchangePortTypeServiceInput.Header = field(
        metadata={
            "name": "Header",
            "type": "Element",
        }
    )
    body: BookingAirExchangePortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Header:
        session_context: SessionContext = field(
            metadata={
                "name": "SessionContext",
                "type": "Element",
                "namespace": "http://www.travelport.com/soa/common/security/SessionContext_v1",
            }
        )

    @dataclass(kw_only=True)
    class Body:
        booking_air_exchange_req: BookingAirExchangeReq = field(
            metadata={
                "name": "BookingAirExchangeReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/sharedBooking_v52_0",
            }
        )
