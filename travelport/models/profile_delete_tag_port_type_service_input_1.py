from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_delete_tag_req_1 import ProfileDeleteTagReq1
from travelport.models.session_context import SessionContext

__NAMESPACE__ = "http://www.travelport.com/service/sharedUprofile_v20_0"


@dataclass(kw_only=True)
class ProfileDeleteTagPortTypeServiceInput1:
    class Meta:
        name = "ProfileDeleteTagPortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: ProfileDeleteTagPortTypeServiceInput1.Header = field(
        metadata={
            "name": "Header",
            "type": "Element",
        }
    )
    body: ProfileDeleteTagPortTypeServiceInput1.Body = field(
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
        profile_delete_tag_req: ProfileDeleteTagReq1 = field(
            metadata={
                "name": "ProfileDeleteTagReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/sharedUprofile_v20_0",
            }
        )
