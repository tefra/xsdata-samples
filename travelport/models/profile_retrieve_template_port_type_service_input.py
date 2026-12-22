from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.profile_retrieve_template_req import (
    ProfileRetrieveTemplateReq,
)

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


@dataclass(kw_only=True)
class ProfileRetrieveTemplatePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: ProfileRetrieveTemplatePortTypeServiceInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: ProfileRetrieveTemplatePortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        profile_retrieve_template_req: ProfileRetrieveTemplateReq = field(
            metadata={
                "name": "ProfileRetrieveTemplateReq",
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
