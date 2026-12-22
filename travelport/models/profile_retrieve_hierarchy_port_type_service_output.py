from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.error_info_5 import ErrorInfo5
from travelport.models.profile_retrieve_hierarchy_rsp import (
    ProfileRetrieveHierarchyRsp,
)

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


@dataclass(kw_only=True)
class ProfileRetrieveHierarchyPortTypeServiceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: ProfileRetrieveHierarchyPortTypeServiceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        profile_retrieve_hierarchy_rsp: ProfileRetrieveHierarchyRsp | None = (
            field(
                default=None,
                metadata={
                    "name": "ProfileRetrieveHierarchyRsp",
                    "type": "Element",
                    "namespace": "http://www.travelport.com/schema/uprofile_v37_0",
                },
            )
        )
        fault: (
            ProfileRetrieveHierarchyPortTypeServiceOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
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
                ProfileRetrieveHierarchyPortTypeServiceOutput.Body.Fault.Detail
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
