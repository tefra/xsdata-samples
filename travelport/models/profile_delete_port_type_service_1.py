from __future__ import annotations

from travelport.models.profile_delete_port_type_service_input_1 import (
    ProfileDeletePortTypeServiceInput1,
)
from travelport.models.profile_delete_port_type_service_output_1 import (
    ProfileDeletePortTypeServiceOutput1,
)

__NAMESPACE__ = "http://www.travelport.com/service/sharedUprofile_v20_0"


class ProfileDeletePortTypeService1:
    style = "document"
    location = "http://localhost:9080/kestrel/UProfileSharedService"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://localhost:9080/kestrel/UProfileSharedService"
    input = ProfileDeletePortTypeServiceInput1
    output = ProfileDeletePortTypeServiceOutput1
