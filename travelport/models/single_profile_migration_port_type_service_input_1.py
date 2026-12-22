from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.session_context import SessionContext
from travelport.models.single_profile_migration_req_1 import (
    SingleProfileMigrationReq1,
)

__NAMESPACE__ = "http://www.travelport.com/service/sharedUprofile_v20_0"


@dataclass(kw_only=True)
class SingleProfileMigrationPortTypeServiceInput1:
    class Meta:
        name = "SingleProfileMigrationPortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: SingleProfileMigrationPortTypeServiceInput1.Header = field(
        metadata={
            "name": "Header",
            "type": "Element",
        }
    )
    body: SingleProfileMigrationPortTypeServiceInput1.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Header:
        session_context: SessionContext = field(
            metadata={
                "name": "SessionContext",
                "type": "Element",
                "namespace": "http://www.travelport.com/soa/common/security/SessionContext_v1",
            }
        )

    @dataclass(kw_only=True)
    class Body:
        single_profile_migration_req: SingleProfileMigrationReq1 = field(
            metadata={
                "name": "SingleProfileMigrationReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/sharedUprofile_v20_0",
            }
        )
