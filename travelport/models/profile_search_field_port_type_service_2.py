from __future__ import annotations

from travelport.models.profile_search_field_port_type_service_input_2 import (
    ProfileSearchFieldPortTypeServiceInput2,
)
from travelport.models.profile_search_field_port_type_service_output_2 import (
    ProfileSearchFieldPortTypeServiceOutput2,
)

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


class ProfileSearchFieldPortTypeService2:
    style = "document"
    location = "http://localhost:8080/kestrel/UProfileService"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://localhost:8080/kestrel/UProfileService"
    input = ProfileSearchFieldPortTypeServiceInput2
    output = ProfileSearchFieldPortTypeServiceOutput2
