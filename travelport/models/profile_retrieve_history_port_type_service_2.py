from __future__ import annotations

from travelport.models.profile_retrieve_history_port_type_service_input_2 import (
    ProfileRetrieveHistoryPortTypeServiceInput2,
)
from travelport.models.profile_retrieve_history_port_type_service_output_2 import (
    ProfileRetrieveHistoryPortTypeServiceOutput2,
)

__NAMESPACE__ = "http://www.travelport.com/service/uprofile_v37_0"


class ProfileRetrieveHistoryPortTypeService2:
    style = "document"
    location = "http://localhost:8080/kestrel/UProfileService"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://localhost:8080/kestrel/UProfileService"
    input = ProfileRetrieveHistoryPortTypeServiceInput2
    output = ProfileRetrieveHistoryPortTypeServiceOutput2
