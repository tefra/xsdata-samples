from __future__ import annotations

from ihe.models.pdqsupplier_port_type_pdqsupplier_quqi_in000003_uv01_continue_input import (
    PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01ContinueInput,
)
from ihe.models.pdqsupplier_port_type_pdqsupplier_quqi_in000003_uv01_continue_output import (
    PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01ContinueOutput,
)

__NAMESPACE__ = "urn:ihe:iti:pdqv3:2007"


class PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01Continue:
    style = "document"
    location = "http://example.org/PDQSupplier_Soap12"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:hl7-org:v3:QUQI_IN000003UV01_Continue"
    input = PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01ContinueInput
    output = PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01ContinueOutput
