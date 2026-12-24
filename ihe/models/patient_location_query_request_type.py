from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ii import Ii

__NAMESPACE__ = "urn:ihe:iti:xcpd:2009"


@dataclass(kw_only=True)
class PatientLocationQueryRequestType:
    """
    Parameters
    ----------
    requested_patient_id
        The Patient Identifier known by the responder
    """

    requested_patient_id: Ii = field(
        metadata={
            "name": "RequestedPatientId",
            "type": "Element",
            "namespace": "urn:ihe:iti:xcpd:2009",
        }
    )
