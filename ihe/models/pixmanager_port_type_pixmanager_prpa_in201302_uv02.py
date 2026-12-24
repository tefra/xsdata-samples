from __future__ import annotations

from ihe.models.pixmanager_port_type_pixmanager_prpa_in201302_uv02_input import (
    PixmanagerPortTypePixmanagerPrpaIn201302Uv02Input,
)
from ihe.models.pixmanager_port_type_pixmanager_prpa_in201302_uv02_output import (
    PixmanagerPortTypePixmanagerPrpaIn201302Uv02Output,
)

__NAMESPACE__ = "urn:ihe:iti:pixv3:2007"


class PixmanagerPortTypePixmanagerPrpaIn201302Uv02:
    style = "document"
    location = "http://servicelocation/PIXManager_Soap12"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:hl7-org:v3:PRPA_IN201302UV02"
    input = PixmanagerPortTypePixmanagerPrpaIn201302Uv02Input
    output = PixmanagerPortTypePixmanagerPrpaIn201302Uv02Output
