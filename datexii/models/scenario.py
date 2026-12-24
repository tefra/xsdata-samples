from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.cause_type_enum_2 import CauseTypeEnum2
from datexii.models.detailed_cause_type import DetailedCauseType
from datexii.models.extension_type import ExtensionType
from datexii.models.impact_kind import ImpactKind
from datexii.models.location_reference import LocationReference
from datexii.models.multilingual_string import MultilingualString
from datexii.models.organisation_reference import OrganisationReference
from datexii.models.overall_period import OverallPeriod
from datexii.models.strategy import Strategy

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class Scenario:
    external_identification: str | None = field(
        default=None,
        metadata={
            "name": "externalIdentification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "max_length": 1024,
        },
    )
    version_time: XmlDateTime = field(
        metadata={
            "name": "versionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    situation_type: list[CauseTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "situationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    emergency_services_accessibility: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "emergencyServicesAccessibility",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "max_length": 1024,
        },
    )
    scenario_director: OrganisationReference | None = field(
        default=None,
        metadata={
            "name": "scenarioDirector",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    situation_filter: list[str] = field(
        default_factory=list,
        metadata={
            "name": "situationFilter",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "max_length": 1024,
        },
    )
    strategy: list[Strategy] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    impact_kind: ImpactKind | None = field(
        default=None,
        metadata={
            "name": "impactKind",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    problem_location: LocationReference | None = field(
        default=None,
        metadata={
            "name": "problemLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    scheduled_scenario_validity: OverallPeriod | None = field(
        default=None,
        metadata={
            "name": "scheduledScenarioValidity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    situation_type_detail: list[DetailedCauseType] = field(
        default_factory=list,
        metadata={
            "name": "situationTypeDetail",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    scenario_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_scenarioExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
