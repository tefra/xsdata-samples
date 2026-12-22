from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_retrieve_history_req_2 import (
    ProfileRetrieveHistoryReq2,
)

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


@dataclass(kw_only=True)
class ProfileRetrieveHistoryPortTypeServiceInput2:
    class Meta:
        name = "ProfileRetrieveHistoryPortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: ProfileRetrieveHistoryPortTypeServiceInput2.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        profile_retrieve_history_req: ProfileRetrieveHistoryReq2 = field(
            metadata={
                "name": "ProfileRetrieveHistoryReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/uprofile_v37_0",
            }
        )
