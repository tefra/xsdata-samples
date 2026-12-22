from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from travelport.models.error_info_2 import ErrorInfo2
from travelport.models.single_profile_migration_rsp_1 import (
    SingleProfileMigrationRsp1,
)

__NAMESPACE__ = "http://www.travelport.com/service/sharedUprofile_v20_0"


@dataclass(kw_only=True)
class SingleProfileMigrationPortTypeServiceOutput1:
    class Meta:
        name = "SingleProfileMigrationPortType_service_output"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: SingleProfileMigrationPortTypeServiceOutput1.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: SingleProfileMigrationPortTypeServiceOutput1.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        single_profile_migration_rsp: SingleProfileMigrationRsp1 | None = (
            field(
                default=None,
                metadata={
                    "name": "SingleProfileMigrationRsp",
                    "type": "Element",
                    "namespace": "http://www.travelport.com/schema/sharedUprofile_v20_0",
                },
            )
        )
        fault: (
            SingleProfileMigrationPortTypeServiceOutput1.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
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
                SingleProfileMigrationPortTypeServiceOutput1.Body.Fault.Detail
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
                error_info: ErrorInfo2 | None = field(
                    default=None,
                    metadata={
                        "name": "ErrorInfo",
                        "type": "Element",
                        "namespace": "http://www.travelport.com/schema/uprofileCommon_v30_0",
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
