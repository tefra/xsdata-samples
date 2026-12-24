from __future__ import annotations

from ihe.models.pdqsupplier_port_type_pdqsupplier_quqi_in000003_uv01_cancel_input import (
    PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01CancelInput,
)
from ihe.models.pdqsupplier_port_type_pdqsupplier_quqi_in000003_uv01_cancel_output import (
    PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01CancelOutput,
)

__NAMESPACE__ = "urn:ihe:iti:pdqv3:2007"


class PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01Cancel:
    style = "document"
    location = "http://example.org/PDQSupplier_Soap12"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:hl7-org:v3:QUQI_IN000003UV01_Cancel"
    input = PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01CancelInput
    output = PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01CancelOutput
