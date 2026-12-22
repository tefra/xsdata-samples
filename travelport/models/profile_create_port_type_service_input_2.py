from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_create_req_2 import ProfileCreateReq2

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


@dataclass(kw_only=True)
class ProfileCreatePortTypeServiceInput2:
    class Meta:
        name = "ProfileCreatePortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: ProfileCreatePortTypeServiceInput2.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        profile_create_req: ProfileCreateReq2 = field(
            metadata={
                "name": "ProfileCreateReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/uprofile_v37_0",
            }
        )
