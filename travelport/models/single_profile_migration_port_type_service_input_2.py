from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.single_profile_migration_req_2 import (
    SingleProfileMigrationReq2,
)

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


@dataclass(kw_only=True)
class SingleProfileMigrationPortTypeServiceInput2:
    class Meta:
        name = "SingleProfileMigrationPortType_service_input"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SingleProfileMigrationPortTypeServiceInput2.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        single_profile_migration_req: SingleProfileMigrationReq2 = field(
            metadata={
                "name": "SingleProfileMigrationReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/uprofile_v37_0",
            }
        )
