from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt080000_uv_automation_specimen_observation_event import (
    CoctMt080000UvAutomationSpecimenObservationEvent,
)
from ihe.models.coct_mt080000_uv_specimen_observation_event import (
    CoctMt080000UvSpecimenObservationEvent,
)
from ihe.models.context_control import ContextControl
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.int_mod import Int
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.participation_target_subject import ParticipationTargetSubject

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt080000UvSubject4:
    class Meta:
        name = "COCT_MT080000UV.Subject4"

    realm_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "realmCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    type_id: Ii | None = field(
        default=None,
        metadata={
            "name": "typeId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    template_id: list[Ii] = field(
        default_factory=list,
        metadata={
            "name": "templateId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    sequence_number: Int | None = field(
        default=None,
        metadata={
            "name": "sequenceNumber",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    time: IvlTs | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    specimen_observation_event_or_automation_specimen_observation_event: (
        CoctMt080000UvSpecimenObservationEvent
        | CoctMt080000UvAutomationSpecimenObservationEvent
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "specimenObservationEvent",
                    "type": CoctMt080000UvSpecimenObservationEvent,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "automationSpecimenObservationEvent",
                    "type": CoctMt080000UvAutomationSpecimenObservationEvent,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    type_code: ParticipationTargetSubject = field(
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        }
    )
    context_control_code: ContextControl = field(
        default=ContextControl.ON,
        metadata={
            "name": "contextControlCode",
            "type": "Attribute",
        },
    )
