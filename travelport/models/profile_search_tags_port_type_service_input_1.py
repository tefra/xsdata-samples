from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_search_tags_req_1 import ProfileSearchTagsReq1
from travelport.models.session_context import SessionContext

__NAMESPACE__ = "http://www.travelport.com/service/sharedUprofile_v20_0"


@dataclass(kw_only=True)
class ProfileSearchTagsPortTypeServiceInput1:
    class Meta:
        name = "ProfileSearchTagsPortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: ProfileSearchTagsPortTypeServiceInput1.Header = field(
        metadata={
            "name": "Header",
            "type": "Element",
        }
    )
    body: ProfileSearchTagsPortTypeServiceInput1.Body = field(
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
        profile_search_tags_req: ProfileSearchTagsReq1 = field(
            metadata={
                "name": "ProfileSearchTagsReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/sharedUprofile_v20_0",
            }
        )
