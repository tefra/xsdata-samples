from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_create_tags_req_2 import ProfileCreateTagsReq2

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


@dataclass(kw_only=True)
class ProfileCreateTagsPortTypeServiceInput2:
    class Meta:
        name = "ProfileCreateTagsPortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: ProfileCreateTagsPortTypeServiceInput2.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: ProfileCreateTagsPortTypeServiceInput2.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        profile_create_tags_req: ProfileCreateTagsReq2 = field(
            metadata={
                "name": "ProfileCreateTagsReq",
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
