from __future__ import annotations

from ihe.models.pixmanager_port_type_pixmanager_prpa_in201309_uv02_input import (
    PixmanagerPortTypePixmanagerPrpaIn201309Uv02Input,
)
from ihe.models.pixmanager_port_type_pixmanager_prpa_in201309_uv02_output import (
    PixmanagerPortTypePixmanagerPrpaIn201309Uv02Output,
)

__NAMESPACE__ = "urn:ihe:iti:pixv3:2007"


class PixmanagerPortTypePixmanagerPrpaIn201309Uv02:
    style = "document"
    location = "http://servicelocation/PIXManager_Soap12"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:hl7-org:v3:PRPA_IN201309UV02"
    input = PixmanagerPortTypePixmanagerPrpaIn201309Uv02Input
    output = PixmanagerPortTypePixmanagerPrpaIn201309Uv02Output
