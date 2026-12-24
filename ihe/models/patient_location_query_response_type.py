from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ii import Ii

__NAMESPACE__ = "urn:ihe:iti:xcpd:2009"


@dataclass(kw_only=True)
class PatientLocationQueryResponseType:
    patient_location_response: list[
        PatientLocationQueryResponseType.PatientLocationResponse
    ] = field(
        default_factory=list,
        metadata={
            "name": "PatientLocationResponse",
            "type": "Element",
            "namespace": "urn:ihe:iti:xcpd:2009",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class PatientLocationResponse:
        """
        Parameters
        ----------
        home_community_id
            This is the unique identifier of the community that knows of the
            patient
        corresponding_patient_id
            This is the patient identifier as known in the community
            identified by homeCommunityId
        requested_patient_id
            This is the patient identifier from the pation location request
        """

        home_community_id: str = field(
            metadata={
                "name": "HomeCommunityId",
                "type": "Element",
                "namespace": "urn:ihe:iti:xcpd:2009",
            }
        )
        corresponding_patient_id: Ii = field(
            metadata={
                "name": "CorrespondingPatientId",
                "type": "Element",
                "namespace": "urn:ihe:iti:xcpd:2009",
            }
        )
        requested_patient_id: Ii = field(
            metadata={
                "name": "RequestedPatientId",
                "type": "Element",
                "namespace": "urn:ihe:iti:xcpd:2009",
            }
        )
