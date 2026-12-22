from __future__ import annotations

from travelport.models.universal_record_retrieve_service_port_type_service_input import (
    UniversalRecordRetrieveServicePortTypeServiceInput,
)
from travelport.models.universal_record_retrieve_service_port_type_service_output import (
    UniversalRecordRetrieveServicePortTypeServiceOutput,
)

__NAMESPACE__ = "http://www.travelport.com/service/universal_v52_0"


class UniversalRecordRetrieveServicePortTypeService:
    style = "document"
    location = "http://localhost:8080/kestrel/UniversalRecordService"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://localhost:8080/kestrel/UniversalRecordService"
    input = UniversalRecordRetrieveServicePortTypeServiceInput
    output = UniversalRecordRetrieveServicePortTypeServiceOutput
