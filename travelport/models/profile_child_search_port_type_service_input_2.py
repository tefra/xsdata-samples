from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_child_search_req_2 import ProfileChildSearchReq2

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


@dataclass(kw_only=True)
class ProfileChildSearchPortTypeServiceInput2:
    class Meta:
        name = "ProfileChildSearchPortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: ProfileChildSearchPortTypeServiceInput2.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        profile_child_search_req: ProfileChildSearchReq2 = field(
            metadata={
                "name": "ProfileChildSearchReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/uprofile_v37_0",
            }
        )
