from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.actions_structure import ActionsStructure
from siri.models.affects_scope_structure import AffectsScopeStructure
from siri.models.alert_cause import AlertCause
from siri.models.audience_enumeration import AudienceEnumeration
from siri.models.control_action_ref_structure import ControlActionRefStructure
from siri.models.day_type import DayType
from siri.models.defaulted_text_structure import DefaultedTextStructure
from siri.models.environment_reason import EnvironmentReason
from siri.models.environment_sub_reason import EnvironmentSubReason
from siri.models.equipment_reason import EquipmentReason
from siri.models.equipment_sub_reason import EquipmentSubReason
from siri.models.extensions_1 import Extensions1
from siri.models.half_open_timestamp_output_range_structure import (
    HalfOpenTimestampOutputRangeStructure,
)
from siri.models.image_structure import ImageStructure
from siri.models.info_link_structure_2 import InfoLinkStructure2
from siri.models.information_status_enum import InformationStatusEnum
from siri.models.miscellaneous_reason import MiscellaneousReason
from siri.models.miscellaneous_sub_reason import MiscellaneousSubReason
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.personnel_reason import PersonnelReason
from siri.models.personnel_sub_reason import PersonnelSubReason
from siri.models.probability_of_occurrence_enum import (
    ProbabilityOfOccurrenceEnum,
)
from siri.models.pt_consequences_structure import PtConsequencesStructure
from siri.models.public_event_type_enum import PublicEventTypeEnum
from siri.models.quality_index_enumeration import QualityIndexEnumeration
from siri.models.report_type import ReportType
from siri.models.scope_type_enumeration import ScopeTypeEnumeration
from siri.models.sensitivity_enumeration import SensitivityEnumeration
from siri.models.severity import Severity
from siri.models.situation_element_structure import SituationElementStructure
from siri.models.situation_record import SituationRecord
from siri.models.undefined_reason import UndefinedReason
from siri.models.unknown_reason import UnknownReason
from siri.models.verification_status_enumeration import (
    VerificationStatusEnumeration,
)
from siri.models.workflow_status_enumeration import WorkflowStatusEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RoadSituationElementStructure(SituationElementStructure):
    """
    Type for individual PT SITUATION.

    :ivar verification: Whether the SITUATION has been verified.
    :ivar progress: ProgressStatus. One of a specified set of overall
        processing states assigned to SITUATION. For example, 'Draft'
        for not yet published; 'Published' for live SITUATIONs; 'Closed'
        indicates a completed SITUATION.
    :ivar quality_index: Assessement of likely correctness of data.
        Default is reliable
    :ivar reality: Whether SITUATION is real or a test.
    :ivar likelihood: Likellihood of a future situation happening.
    :ivar publication: DEPRECATED - Use the element Progress instead,
        which provides an enumeration of possible values detailed in
        WorkflowStatusEnumeration. Publishing status one of a specified
        set of substates to which a SITUATION can be assigned. -v2.1
    :ivar validity_period: Overall inclusive Period of applicability of
        SITUATION.
    :ivar repetitions: Situation applies only on the repeated day types
        within the overall validity period(s). For example, Sunday.
    :ivar publication_window: Publication Window for SITUATION if
        different from validity period.
    :ivar alert_cause:
    :ivar unknown_reason: DEPRECATED since SIRI 2.1 - use only
        AlertCause.
    :ivar miscellaneous_reason: DEPRECATED since SIRI 2.1 - use only
        AlertCause.
    :ivar personnel_reason: DEPRECATED since SIRI 2.1 - use only
        AlertCause.
    :ivar equipment_reason: DEPRECATED since SIRI 2.1 - use only
        AlertCause.
    :ivar environment_reason: DEPRECATED since SIRI 2.1 - use only
        AlertCause.
    :ivar undefined_reason: DEPRECATED since SIRI 2.1 - use only
        AlertCause.
    :ivar miscellaneous_sub_reason:
    :ivar personnel_sub_reason:
    :ivar equipment_sub_reason:
    :ivar environment_sub_reason:
    :ivar public_event_reason: Structured classification of Public
        Event, from which a standardized message can be generated.
    :ivar reason_name: Textual classification of nature of SITUATION,
        from which a standardized message can be generated. Not normally
        needed, except when TpegReason and PublicEventReason are absent.
        (Unbounded since SIRI 2.0)
    :ivar control_action_ref: Reference to a ControlAction being a
        reason for the situation. It is place in the ReasonGroup to
        emphasise that the CONTROL ACTION is the reason for the
        SITUATION, and not the way around: in the opposite case (a
        SITUATION being the reason for the CONTROL ACTION, some weather
        condition, or an accident, for example) the CONTROL ACTION will
        refer the SITUATION. Note that if the ControlAction is the
        master ControlAction of a GroupOfControlActions it is assumed
        that the reference is valid for all the ControlActions of the
        group.
    :ivar severity:
    :ivar priority: Arbitrary rating of priority 1-High.
    :ivar sensitivity: Confidentiality of SITUATION.
    :ivar audience: Intended audience of SITUATION.
    :ivar scope_type: Nature of scope, e.g. general, network.
    :ivar report_type:
    :ivar planned: Whether the SITUATION was planned (e.g. engineering
        works) or unplanned (e.g. service alteration). Default is
        'false', i.e. unplanned.
    :ivar keywords: A whitespace-separated list of arbitrary application
        specific classifiers, tags or message categories for filtering
        or display, for example as icons on a situation map. Can be
        overwritten in an individual action.
    :ivar secondary_reasons: Additional reasons
    :ivar language: Default language.
    :ivar summary: Summary of SITUATION. If absent should be generated
        from structure elements, and/or by condensing Description.
        (Unbounded since SIRI 2.0)
    :ivar description: Description of SITUATION. Should not repeat any
        strap line included in Summary. (Unbounded since SIRI 2.0)
    :ivar detail: Additional descriptive details about the SITUATION
        (Unbounded since SIRI 2.0).
    :ivar advice: Further advice to passengers. (Unbounded since SIRI
        2.0)
    :ivar internal: For internal information only, not passenger
        relevant
    :ivar images: Any images associated with SITUATION.
    :ivar info_links: Hyperlinks to other resources associated with
        SITUATION.
    :ivar affects: Structured model identifying parts of transport
        network affected by SITUATION. OPERATOR and Network values will
        be defaulted to values in general Context unless explicitly
        overridden.
    :ivar consequences: Structured model describing effect of the
        SITUATION on PT system.
    :ivar publishing_actions: Structured model describing distribution
        actions to handle SITUATION. Any actions stated completely
        replace those from Context. If no actions are stated, any
        actions from general Context are used.
    :ivar situation_record: Datex2 SITUATION Record.
    :ivar extensions:
    """

    verification: VerificationStatusEnumeration | None = field(
        default=None,
        metadata={
            "name": "Verification",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    progress: WorkflowStatusEnumeration | None = field(
        default=None,
        metadata={
            "name": "Progress",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "open",
        },
    )
    quality_index: QualityIndexEnumeration | None = field(
        default=None,
        metadata={
            "name": "QualityIndex",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "reliable",
        },
    )
    reality: InformationStatusEnum | None = field(
        default=None,
        metadata={
            "name": "Reality",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    likelihood: ProbabilityOfOccurrenceEnum | None = field(
        default=None,
        metadata={
            "name": "Likelihood",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    publication: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Publication",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    validity_period: list[HalfOpenTimestampOutputRangeStructure] = field(
        default_factory=list,
        metadata={
            "name": "ValidityPeriod",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
    repetitions: RoadSituationElementStructure.Repetitions | None = field(
        default=None,
        metadata={
            "name": "Repetitions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    publication_window: list[HalfOpenTimestampOutputRangeStructure] = field(
        default_factory=list,
        metadata={
            "name": "PublicationWindow",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    alert_cause: AlertCause | None = field(
        default=None,
        metadata={
            "name": "AlertCause",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    unknown_reason: UnknownReason | None = field(
        default=None,
        metadata={
            "name": "UnknownReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    miscellaneous_reason: MiscellaneousReason | None = field(
        default=None,
        metadata={
            "name": "MiscellaneousReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    personnel_reason: PersonnelReason | None = field(
        default=None,
        metadata={
            "name": "PersonnelReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    equipment_reason: EquipmentReason | None = field(
        default=None,
        metadata={
            "name": "EquipmentReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    environment_reason: EnvironmentReason | None = field(
        default=None,
        metadata={
            "name": "EnvironmentReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    undefined_reason: UndefinedReason | None = field(
        default=None,
        metadata={
            "name": "UndefinedReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    miscellaneous_sub_reason: MiscellaneousSubReason | None = field(
        default=None,
        metadata={
            "name": "MiscellaneousSubReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    personnel_sub_reason: PersonnelSubReason | None = field(
        default=None,
        metadata={
            "name": "PersonnelSubReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    equipment_sub_reason: EquipmentSubReason | None = field(
        default=None,
        metadata={
            "name": "EquipmentSubReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    environment_sub_reason: EnvironmentSubReason | None = field(
        default=None,
        metadata={
            "name": "EnvironmentSubReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    public_event_reason: PublicEventTypeEnum | None = field(
        default=None,
        metadata={
            "name": "PublicEventReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    reason_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "ReasonName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    control_action_ref: ControlActionRefStructure | None = field(
        default=None,
        metadata={
            "name": "ControlActionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    severity: Severity | None = field(
        default=None,
        metadata={
            "name": "Severity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    priority: int | None = field(
        default=None,
        metadata={
            "name": "Priority",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    sensitivity: SensitivityEnumeration | None = field(
        default=None,
        metadata={
            "name": "Sensitivity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    audience: AudienceEnumeration | None = field(
        default=None,
        metadata={
            "name": "Audience",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "public",
        },
    )
    scope_type: ScopeTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "ScopeType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    report_type: ReportType | None = field(
        default=None,
        metadata={
            "name": "ReportType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    planned: bool | None = field(
        default=None,
        metadata={
            "name": "Planned",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    keywords: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Keywords",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "tokens": True,
        },
    )
    secondary_reasons: (
        RoadSituationElementStructure.SecondaryReasons | None
    ) = field(
        default=None,
        metadata={
            "name": "SecondaryReasons",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    language: str | None = field(
        default=None,
        metadata={
            "name": "Language",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "en",
        },
    )
    summary: list[DefaultedTextStructure] = field(
        default_factory=list,
        metadata={
            "name": "Summary",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    description: list[DefaultedTextStructure] = field(
        default_factory=list,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    detail: list[DefaultedTextStructure] = field(
        default_factory=list,
        metadata={
            "name": "Detail",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    advice: list[DefaultedTextStructure] = field(
        default_factory=list,
        metadata={
            "name": "Advice",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    internal: DefaultedTextStructure | None = field(
        default=None,
        metadata={
            "name": "Internal",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    images: RoadSituationElementStructure.Images | None = field(
        default=None,
        metadata={
            "name": "Images",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    info_links: RoadSituationElementStructure.InfoLinks | None = field(
        default=None,
        metadata={
            "name": "InfoLinks",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    affects: AffectsScopeStructure | None = field(
        default=None,
        metadata={
            "name": "Affects",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    consequences: PtConsequencesStructure | None = field(
        default=None,
        metadata={
            "name": "Consequences",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    publishing_actions: ActionsStructure | None = field(
        default=None,
        metadata={
            "name": "PublishingActions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_record: SituationRecord | None = field(
        default=None,
        metadata={
            "name": "SituationRecord",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class Repetitions:
        day_type: list[DayType] = field(
            default_factory=list,
            metadata={
                "name": "DayType",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class SecondaryReasons:
        """
        :ivar reason: Reason
        """

        reason: list[RoadSituationElementStructure.SecondaryReasons.Reason] = (
            field(
                default_factory=list,
                metadata={
                    "name": "Reason",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                    "min_occurs": 1,
                },
            )
        )

        @dataclass(kw_only=True)
        class Reason:
            """
            :ivar alert_cause:
            :ivar unknown_reason: DEPRECATED since SIRI 2.1 - use only
                AlertCause.
            :ivar miscellaneous_reason: DEPRECATED since SIRI 2.1 - use
                only AlertCause.
            :ivar personnel_reason: DEPRECATED since SIRI 2.1 - use only
                AlertCause.
            :ivar equipment_reason: DEPRECATED since SIRI 2.1 - use only
                AlertCause.
            :ivar environment_reason: DEPRECATED since SIRI 2.1 - use
                only AlertCause.
            :ivar undefined_reason: DEPRECATED since SIRI 2.1 - use only
                AlertCause.
            :ivar miscellaneous_sub_reason:
            :ivar personnel_sub_reason:
            :ivar equipment_sub_reason:
            :ivar environment_sub_reason:
            :ivar public_event_reason: Structured classification of
                Public Event, from which a standardized message can be
                generated.
            :ivar reason_name: Textual classification of nature of
                SITUATION, from which a standardized message can be
                generated. Not normally needed, except when TpegReason
                and PublicEventReason are absent. (Unbounded since SIRI
                2.0)
            :ivar control_action_ref: Reference to a ControlAction being
                a reason for the situation. It is place in the
                ReasonGroup to emphasise that the CONTROL ACTION is the
                reason for the SITUATION, and not the way around: in the
                opposite case (a SITUATION being the reason for the
                CONTROL ACTION, some weather condition, or an accident,
                for example) the CONTROL ACTION will refer the
                SITUATION. Note that if the ControlAction is the master
                ControlAction of a GroupOfControlActions it is assumed
                that the reference is valid for all the ControlActions
                of the group.
            """

            alert_cause: AlertCause | None = field(
                default=None,
                metadata={
                    "name": "AlertCause",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            unknown_reason: UnknownReason | None = field(
                default=None,
                metadata={
                    "name": "UnknownReason",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            miscellaneous_reason: MiscellaneousReason | None = field(
                default=None,
                metadata={
                    "name": "MiscellaneousReason",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            personnel_reason: PersonnelReason | None = field(
                default=None,
                metadata={
                    "name": "PersonnelReason",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            equipment_reason: EquipmentReason | None = field(
                default=None,
                metadata={
                    "name": "EquipmentReason",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            environment_reason: EnvironmentReason | None = field(
                default=None,
                metadata={
                    "name": "EnvironmentReason",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            undefined_reason: UndefinedReason | None = field(
                default=None,
                metadata={
                    "name": "UndefinedReason",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            miscellaneous_sub_reason: MiscellaneousSubReason | None = field(
                default=None,
                metadata={
                    "name": "MiscellaneousSubReason",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            personnel_sub_reason: PersonnelSubReason | None = field(
                default=None,
                metadata={
                    "name": "PersonnelSubReason",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            equipment_sub_reason: EquipmentSubReason | None = field(
                default=None,
                metadata={
                    "name": "EquipmentSubReason",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            environment_sub_reason: EnvironmentSubReason | None = field(
                default=None,
                metadata={
                    "name": "EnvironmentSubReason",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            public_event_reason: PublicEventTypeEnum | None = field(
                default=None,
                metadata={
                    "name": "PublicEventReason",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            reason_name: list[NaturalLanguageStringStructure] = field(
                default_factory=list,
                metadata={
                    "name": "ReasonName",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            control_action_ref: ControlActionRefStructure | None = field(
                default=None,
                metadata={
                    "name": "ControlActionRef",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )

    @dataclass(kw_only=True)
    class Images:
        """
        :ivar image: Image description.
        """

        image: list[ImageStructure] = field(
            default_factory=list,
            metadata={
                "name": "Image",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class InfoLinks:
        """
        :ivar info_link: Hyperlink description.
        """

        info_link: list[InfoLinkStructure2] = field(
            default_factory=list,
            metadata={
                "name": "InfoLink",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
