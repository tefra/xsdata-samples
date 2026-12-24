from __future__ import annotations

from dataclasses import dataclass

from ihe.models.patient_location_query_response_type import (
    PatientLocationQueryResponseType,
)

__NAMESPACE__ = "urn:ihe:iti:xcpd:2009"


@dataclass(kw_only=True)
class PatientLocationQueryResponse(PatientLocationQueryResponseType):
    class Meta:
        namespace = "urn:ihe:iti:xcpd:2009"
