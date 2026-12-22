from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_delete_req_2 import ProfileDeleteReq2

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


@dataclass(kw_only=True)
class ProfileDeletePortTypeServiceInput2:
    class Meta:
        name = "ProfileDeletePortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: ProfileDeletePortTypeServiceInput2.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        profile_delete_req: ProfileDeleteReq2 = field(
            metadata={
                "name": "ProfileDeleteReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/uprofile_v37_0",
            }
        )
