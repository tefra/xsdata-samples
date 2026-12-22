from __future__ import annotations

from siri.models.siri_producer_rpc_port_data_supply_input import (
    SiriProducerRpcPortDataSupplyInput,
)
from siri.models.siri_producer_rpc_port_data_supply_output import (
    SiriProducerRpcPortDataSupplyOutput,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


class SiriProducerRpcPortDataSupply:
    style = "rpc"
    location = "http://www.siri-service-location.com"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "DataSupply"
    input = SiriProducerRpcPortDataSupplyInput
    output = SiriProducerRpcPortDataSupplyOutput
