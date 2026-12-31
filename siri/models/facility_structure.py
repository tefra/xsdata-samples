from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.accessibility_assessment_structure import (
    AccessibilityAssessmentStructure,
)
from siri.models.all_facilities_feature_structure import (
    AllFacilitiesFeatureStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.facility_accessibility_group_limitations import (
    FacilityAccessibilityGroupLimitations,
)
from siri.models.facility_accessibility_group_suitabilities import (
    FacilityAccessibilityGroupSuitabilities,
)
from siri.models.facility_category_enumeration import (
    FacilityCategoryEnumeration,
)
from siri.models.facility_location_structure import FacilityLocationStructure
from siri.models.monitoring_validity_condition_structure import (
    MonitoringValidityConditionStructure,
)
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.organisation_ref_structure import OrganisationRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityStructure:
    """
    Type for description of the MONITORED FACILITY itself.

    :ivar facility_code: Identifier of Facility.
    :ivar description: Textual description of the facility. (Unbounded
        since SIRI 2.0)
    :ivar facility_class: Type of facility (several types may be
        associated to a single facility)
    :ivar features: Features of service.
    :ivar owner_ref: Reference to identifier of owner of facility.
    :ivar owner_name: Textual description of the owner of the facility.
    :ivar validity_condition: When Facility is normally available. If
        not specified, default is 'always'. Values are Logically ANDed
        together.
    :ivar facility_location: Describes where the facility is located.
        The location is a Transmodel object reference or an NeTEx object
        reference.
    :ivar limitations: Limitation of facility.
    :ivar suitabilities: Suitabilities of facility for specific
        passenger needs.
    :ivar accessibility_assessment: Accessibility of the facility.
    :ivar extensions:
    """

    facility_code: str | None = field(
        default=None,
        metadata={
            "name": "FacilityCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    description: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_class: list[FacilityCategoryEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "FacilityClass",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    features: FacilityStructure.Features | None = field(
        default=None,
        metadata={
            "name": "Features",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    owner_ref: OrganisationRefStructure | None = field(
        default=None,
        metadata={
            "name": "OwnerRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    owner_name: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "OwnerName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    validity_condition: MonitoringValidityConditionStructure | None = field(
        default=None,
        metadata={
            "name": "ValidityCondition",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_location: FacilityLocationStructure | None = field(
        default=None,
        metadata={
            "name": "FacilityLocation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    limitations: FacilityAccessibilityGroupLimitations | None = field(
        default=None,
        metadata={
            "name": "Limitations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    suitabilities: FacilityAccessibilityGroupSuitabilities | None = field(
        default=None,
        metadata={
            "name": "Suitabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    accessibility_assessment: AccessibilityAssessmentStructure | None = field(
        default=None,
        metadata={
            "name": "AccessibilityAssessment",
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
    class Features:
        """
        :ivar feature: Description of the feature of the facility.
            Several features may be associated to a single facility.
        """

        feature: list[AllFacilitiesFeatureStructure] = field(
            default_factory=list,
            metadata={
                "name": "Feature",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
