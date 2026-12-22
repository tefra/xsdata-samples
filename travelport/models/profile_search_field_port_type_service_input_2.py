from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_search_field_req_2 import ProfileSearchFieldReq2

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


@dataclass(kw_only=True)
class ProfileSearchFieldPortTypeServiceInput2:
    class Meta:
        name = "ProfileSearchFieldPortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: ProfileSearchFieldPortTypeServiceInput2.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: ProfileSearchFieldPortTypeServiceInput2.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        profile_search_field_req: ProfileSearchFieldReq2 = field(
            metadata={
                "name": "ProfileSearchFieldReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/uprofile_v37_0",
            }
        )

    @dataclass(kw_only=True)
    class Header:
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )
