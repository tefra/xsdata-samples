from __future__ import annotations

from dataclasses import dataclass

from ihe.models.patient_location_query_request_type import (
    PatientLocationQueryRequestType,
)

__NAMESPACE__ = "urn:ihe:iti:xcpd:2009"


@dataclass(kw_only=True)
class PatientLocationQueryRequest(PatientLocationQueryRequestType):
    class Meta:
        namespace = "urn:ihe:iti:xcpd:2009"
