from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_modify_field_req_2 import ProfileModifyFieldReq2

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


@dataclass(kw_only=True)
class ProfileModifyFieldPortTypeServiceInput2:
    class Meta:
        name = "ProfileModifyFieldPortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: ProfileModifyFieldPortTypeServiceInput2.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        profile_modify_field_req: ProfileModifyFieldReq2 = field(
            metadata={
                "name": "ProfileModifyFieldReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/uprofile_v37_0",
            }
        )
