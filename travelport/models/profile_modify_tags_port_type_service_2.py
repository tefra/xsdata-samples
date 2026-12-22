from __future__ import annotations

from travelport.models.profile_modify_tags_port_type_service_input_2 import (
    ProfileModifyTagsPortTypeServiceInput2,
)
from travelport.models.profile_modify_tags_port_type_service_output_2 import (
    ProfileModifyTagsPortTypeServiceOutput2,
)

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


class ProfileModifyTagsPortTypeService2:
    style = "document"
    location = "http://localhost:8080/kestrel/UProfileService"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://localhost:8080/kestrel/UProfileService"
    input = ProfileModifyTagsPortTypeServiceInput2
    output = ProfileModifyTagsPortTypeServiceOutput2
