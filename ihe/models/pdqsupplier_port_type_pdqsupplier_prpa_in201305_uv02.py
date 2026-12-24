from __future__ import annotations

from ihe.models.pdqsupplier_port_type_pdqsupplier_prpa_in201305_uv02_input import (
    PdqsupplierPortTypePdqsupplierPrpaIn201305Uv02Input,
)
from ihe.models.pdqsupplier_port_type_pdqsupplier_prpa_in201305_uv02_output import (
    PdqsupplierPortTypePdqsupplierPrpaIn201305Uv02Output,
)

__NAMESPACE__ = "urn:ihe:iti:pdqv3:2007"


class PdqsupplierPortTypePdqsupplierPrpaIn201305Uv02:
    style = "document"
    location = "http://example.org/PDQSupplier_Soap12"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:hl7-org:v3:PRPA_IN201305UV02"
    input = PdqsupplierPortTypePdqsupplierPrpaIn201305Uv02Input
    output = PdqsupplierPortTypePdqsupplierPrpaIn201305Uv02Output
