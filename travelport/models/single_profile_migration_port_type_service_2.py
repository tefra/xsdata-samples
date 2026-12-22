from __future__ import annotations

from travelport.models.single_profile_migration_port_type_service_input_2 import (
    SingleProfileMigrationPortTypeServiceInput2,
)
from travelport.models.single_profile_migration_port_type_service_output_2 import (
    SingleProfileMigrationPortTypeServiceOutput2,
)

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


class SingleProfileMigrationPortTypeService2:
    style = "document"
    location = "http://localhost:9080/kestrel/UProfileService"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://localhost:9080/kestrel/UProfileService"
    input = SingleProfileMigrationPortTypeServiceInput2
    output = SingleProfileMigrationPortTypeServiceOutput2
