from __future__ import annotations

from dataclasses import dataclass

from cda.models.as_patient_relationship_1 import AsPatientRelationship1

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class AsPatientRelationship(AsPatientRelationship1):
    class Meta:
        name = "asPatientRelationship"
        namespace = "urn:hl7-org:sdtc"
