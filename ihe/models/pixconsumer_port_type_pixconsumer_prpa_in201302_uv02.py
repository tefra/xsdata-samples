from __future__ import annotations

from ihe.models.pixconsumer_port_type_pixconsumer_prpa_in201302_uv02_input import (
    PixconsumerPortTypePixconsumerPrpaIn201302Uv02Input,
)
from ihe.models.pixconsumer_port_type_pixconsumer_prpa_in201302_uv02_output import (
    PixconsumerPortTypePixconsumerPrpaIn201302Uv02Output,
)

__NAMESPACE__ = "urn:ihe:iti:pixv3:2007"


class PixconsumerPortTypePixconsumerPrpaIn201302Uv02:
    style = "document"
    location = "http://servicelocation/PIXConsumer_Soap12"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:hl7-org:v3:PRPA_IN201302UV02"
    input = PixconsumerPortTypePixconsumerPrpaIn201302Uv02Input
    output = PixconsumerPortTypePixconsumerPrpaIn201302Uv02Output
