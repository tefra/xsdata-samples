from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.session_context import SessionContext
from travelport.models.vehicle_location_detail_req import (
    VehicleLocationDetailReq,
)

__NAMESPACE__ = "http://www.travelport.com/service/vehicle_v52_0"


@dataclass(kw_only=True)
class VehicleLocationDetailServicePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: VehicleLocationDetailServicePortTypeServiceInput.Header = field(
        metadata={
            "name": "Header",
            "type": "Element",
        }
    )
    body: VehicleLocationDetailServicePortTypeServiceInput.Body = field(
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
        vehicle_location_detail_req: VehicleLocationDetailReq = field(
            metadata={
                "name": "VehicleLocationDetailReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/vehicle_v52_0",
            }
        )
