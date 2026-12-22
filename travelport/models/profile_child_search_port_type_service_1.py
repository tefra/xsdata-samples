from __future__ import annotations

from travelport.models.profile_child_search_port_type_service_input_1 import (
    ProfileChildSearchPortTypeServiceInput1,
)
from travelport.models.profile_child_search_port_type_service_output_1 import (
    ProfileChildSearchPortTypeServiceOutput1,
)

__NAMESPACE__ = "http://www.travelport.com/service/sharedUprofile_v20_0"


class ProfileChildSearchPortTypeService1:
    style = "document"
    location = "http://localhost:9080/kestrel/UProfileSharedService"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://localhost:9080/kestrel/UProfileSharedService"
    input = ProfileChildSearchPortTypeServiceInput1
    output = ProfileChildSearchPortTypeServiceOutput1
