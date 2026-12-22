from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_create_tags_req_1 import ProfileCreateTagsReq1
from travelport.models.session_context import SessionContext

__NAMESPACE__ = "http://www.travelport.com/service/sharedUprofile_v20_0"


@dataclass(kw_only=True)
class ProfileCreateTagsPortTypeServiceInput1:
    class Meta:
        name = "ProfileCreateTagsPortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: ProfileCreateTagsPortTypeServiceInput1.Header = field(
        metadata={
            "name": "Header",
            "type": "Element",
        }
    )
    body: ProfileCreateTagsPortTypeServiceInput1.Body = field(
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
        profile_create_tags_req: ProfileCreateTagsReq1 = field(
            metadata={
                "name": "ProfileCreateTagsReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/sharedUprofile_v20_0",
            }
        )
