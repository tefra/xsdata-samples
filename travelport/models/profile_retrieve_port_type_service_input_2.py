from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_retrieve_req_2 import ProfileRetrieveReq2

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


@dataclass(kw_only=True)
class ProfileRetrievePortTypeServiceInput2:
    class Meta:
        name = "ProfileRetrievePortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: ProfileRetrievePortTypeServiceInput2.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        profile_retrieve_req: ProfileRetrieveReq2 = field(
            metadata={
                "name": "ProfileRetrieveReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/uprofile_v37_0",
            }
        )
