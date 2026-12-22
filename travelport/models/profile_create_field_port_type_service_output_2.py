from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from travelport.models.error_info_5 import ErrorInfo5
from travelport.models.profile_create_field_rsp_2 import ProfileCreateFieldRsp2

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


@dataclass(kw_only=True)
class ProfileCreateFieldPortTypeServiceOutput2:
    class Meta:
        name = "ProfileCreateFieldPortType_service_output"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: ProfileCreateFieldPortTypeServiceOutput2.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: ProfileCreateFieldPortTypeServiceOutput2.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        profile_create_field_rsp: ProfileCreateFieldRsp2 | None = field(
            default=None,
            metadata={
                "name": "ProfileCreateFieldRsp",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/uprofile_v37_0",
            },
        )
        fault: ProfileCreateFieldPortTypeServiceOutput2.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: QName = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: (
                ProfileCreateFieldPortTypeServiceOutput2.Body.Fault.Detail
                | None
            ) = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )

            @dataclass(kw_only=True)
            class Detail:
                error_info: ErrorInfo5 | None = field(
                    default=None,
                    metadata={
                        "name": "ErrorInfo",
                        "type": "Element",
                        "namespace": "http://www.travelport.com/schema/common_v37_0",
                    },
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
