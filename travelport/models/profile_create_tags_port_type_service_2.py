from __future__ import annotations

from travelport.models.profile_create_tags_port_type_service_input_2 import (
    ProfileCreateTagsPortTypeServiceInput2,
)
from travelport.models.profile_create_tags_port_type_service_output_2 import (
    ProfileCreateTagsPortTypeServiceOutput2,
)

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


class ProfileCreateTagsPortTypeService2:
    style = "document"
    location = "http://localhost:8080/kestrel/UProfileService"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://localhost:8080/kestrel/UProfileService"
    input = ProfileCreateTagsPortTypeServiceInput2
    output = ProfileCreateTagsPortTypeServiceOutput2
