from __future__ import annotations

from travelport.models.single_profile_migration_port_type_service_input_1 import (
    SingleProfileMigrationPortTypeServiceInput1,
)
from travelport.models.single_profile_migration_port_type_service_output_1 import (
    SingleProfileMigrationPortTypeServiceOutput1,
)

__NAMESPACE__ = "http://www.travelport.com/service/sharedUprofile_v20_0"


class SingleProfileMigrationPortTypeService1:
    style = "document"
    location = "http://localhost:9080/kestrel/UProfileSharedService"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://localhost:9080/kestrel/UProfileSharedService"
    input = SingleProfileMigrationPortTypeServiceInput1
    output = SingleProfileMigrationPortTypeServiceOutput1
