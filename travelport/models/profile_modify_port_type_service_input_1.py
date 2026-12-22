from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_modify_req_1 import ProfileModifyReq1
from travelport.models.session_context import SessionContext

__NAMESPACE__ = "http://www.travelport.com/service/sharedUprofile_v20_0"


@dataclass(kw_only=True)
class ProfileModifyPortTypeServiceInput1:
    class Meta:
        name = "ProfileModifyPortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: ProfileModifyPortTypeServiceInput1.Header = field(
        metadata={
            "name": "Header",
            "type": "Element",
        }
    )
    body: ProfileModifyPortTypeServiceInput1.Body = field(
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
        profile_modify_req: ProfileModifyReq1 = field(
            metadata={
                "name": "ProfileModifyReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/sharedUprofile_v20_0",
            }
        )
