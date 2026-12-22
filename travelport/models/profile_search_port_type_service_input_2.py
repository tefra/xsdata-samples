from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_search_req_2 import ProfileSearchReq2

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


@dataclass(kw_only=True)
class ProfileSearchPortTypeServiceInput2:
    class Meta:
        name = "ProfileSearchPortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: ProfileSearchPortTypeServiceInput2.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        profile_search_req: ProfileSearchReq2 = field(
            metadata={
                "name": "ProfileSearchReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/uprofile_v37_0",
            }
        )
