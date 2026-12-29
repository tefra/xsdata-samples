from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any, ForwardRef

from xsdata.models.datatype import XmlDate, XmlDateTime, XmlDuration, XmlTime

from .availability_condition_ref import AvailabilityConditionRef
from .branding_ref import BrandingRef
from .containment_aggregation_structure import ContainmentAggregationStructure
from .day_of_week_enumeration import DayOfWeekEnumeration
from .day_type_ref import DayTypeRef
from .entity_structure import EntityStructure
from .extensions_2 import Extensions2
from .fare_day_type_ref import FareDayTypeRef
from .key_list import KeyList
from .modification_enumeration import ModificationEnumeration
from .multilingual_string import MultilingualString
from .operating_day_ref import OperatingDayRef
from .private_code import PrivateCode
from .private_codes import PrivateCodes
from .properties_of_day_rel_structure import PropertiesOfDayRelStructure
from .relative_operator_enumeration import RelativeOperatorEnumeration
from .service_calendar_ref import ServiceCalendarRef
from .serviced_organisation_ref import ServicedOrganisationRef
from .status_enumeration import StatusEnumeration
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)
from .time_of_day_enumeration import TimeOfDayEnumeration
from .timeband_ref import TimebandRef
from .validity_condition_ref import ValidityConditionRef
from .validity_condition_ref_structure import ValidityConditionRefStructure
from .validity_rule_parameter_ref import ValidityRuleParameterRef
from .validity_trigger_ref import ValidityTriggerRef
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntityInVersionStructure(EntityStructure):
    """
    Type for ENTITY IN VERSION.

    Attributes:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
        data_source_ref_attribute: Name of source of the data.
        created: Date ENTITY was first created.
        changed: Date ENTITY or version was last changed.
        modification: Nature of last modification: new, revise, delete,
            unchanged, delta. Default is "new".
        version: Version number of entity. The value may be "any" or a
            VERSION number adhering to agreed-upon formatting and
            interpretation rules (representing, e.g., a number or a
            date). Consecutive VERSION numbers should be strictly
            increasing.
        status_attribute: Whether ENTITY is currently in use. Default is
            "active".
        derived_from_version_ref_attribute: Version of this object from
            which this version of ENTITY was derived.
        compatible_with_version_frame_version_ref: Version of frame from
            with which this version of ENTITY is compatible. Assumes
            Frame of the same Id as current frame.
        derived_from_object_ref: Identity of object from which this
            object of ENTITY was derived. Normally the same.
    """

    validity_conditions_or_valid_between: Sequence[
        ValidityConditionsRelStructure | ValidBetween
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "validityConditions",
                    "type": ForwardRef("ValidityConditionsRelStructure"),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ValidBetween",
                    "type": ForwardRef("ValidBetween"),
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    alternative_texts: AlternativeTextsRelStructure | None = field(
        default=None,
        metadata={
            "name": "alternativeTexts",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    data_source_ref_attribute: str | None = field(
        default=None,
        metadata={
            "name": "dataSourceRef",
            "type": "Attribute",
        },
    )
    created: XmlDateTime | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    changed: XmlDateTime | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    modification: ModificationEnumeration = field(
        default=ModificationEnumeration.NEW,
        metadata={
            "type": "Attribute",
        },
    )
    version: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    status_attribute: StatusEnumeration = field(
        default=StatusEnumeration.ACTIVE,
        metadata={
            "name": "status",
            "type": "Attribute",
        },
    )
    derived_from_version_ref_attribute: str | None = field(
        default=None,
        metadata={
            "name": "derivedFromVersionRef",
            "type": "Attribute",
        },
    )
    compatible_with_version_frame_version_ref: str | None = field(
        default=None,
        metadata={
            "name": "compatibleWithVersionFrameVersionRef",
            "type": "Attribute",
        },
    )
    derived_from_object_ref: str | None = field(
        default=None,
        metadata={
            "name": "derivedFromObjectRef",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class DataManagedObjectStructure(EntityInVersionStructure):
    """
    Abstract Type for a MANAGED OBJECT.

    Attributes:
        key_list: A list of alternative Key values for an element.
        private_codes: A list of private codes that uniquely identify
            the element. May be used for inter-operating with other
            (legacy) systems. +v2.0
        extensions:
        branding_ref:
        responsibility_set_ref_attribute: Reference to RESPONSIBILITY
            SET for managing the object. If absent, then responsibility
            is same as for containing context of this object.
    """

    key_list: KeyList | None = field(
        default=None,
        metadata={
            "name": "keyList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_codes: PrivateCodes | None = field(
        default=None,
        metadata={
            "name": "privateCodes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    extensions: Extensions2 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    branding_ref: BrandingRef | None = field(
        default=None,
        metadata={
            "name": "BrandingRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    responsibility_set_ref_attribute: str | None = field(
        default=None,
        metadata={
            "name": "responsibilitySetRef",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class VersionedChildStructure(EntityInVersionStructure):
    """
    Type for VERSIONED CHILD.
    """

    extensions: Extensions2 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class AlternativeTextVersionedChildStructure(VersionedChildStructure):
    """
    Type for ALTERNATIVE TEXT.

    Attributes:
        data_managed_object_ref: Object for attribute for which
            ALTERNATIVE TEXT provides an alias. May be omitted if given
            by context.
        text: Name of the entity.
        attribute_name: Name of text attribute for which this is the
            alternative text. Must be an existing attribute name.
        use_for_language: Name of language for which this is to be used.
        order: Order of name. -v2.0
    """

    class Meta:
        name = "AlternativeText_VersionedChildStructure"

    data_managed_object_ref: VersionOfObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "DataManagedObjectRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    text: MultilingualString = field(
        metadata={
            "name": "Text",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    attribute_name: str | None = field(
        default=None,
        metadata={
            "name": "attributeName",
            "type": "Attribute",
        },
    )
    use_for_language: str | None = field(
        default=None,
        metadata={
            "name": "useForLanguage",
            "type": "Attribute",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class OperatingDayVersionStructure(DataManagedObjectStructure):
    """
    Type for an OPERATING DAY.

    Attributes:
        calendar_date: Actual Date of OPERATING DAY. Unique within
            SERVICE CALENDAR.
        service_calendar_ref: Reference to parent SERVICE CALENDAR. If
            given by context, does not need to be given.
        name: Name of OPERATING DAY.
        short_name: Short name of OPERATING DAY.
        day_number: Day Number if different from Id.
        private_code: DEPRECATED - use privateCodes. -v2.0
        earliest_time: Earliest time that day starts.
        day_length: Length of day. Used to work out Latest time that day
            runs to.
    """

    class Meta:
        name = "OperatingDay_VersionStructure"

    calendar_date: XmlDate = field(
        metadata={
            "name": "CalendarDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    service_calendar_ref: ServiceCalendarRef | None = field(
        default=None,
        metadata={
            "name": "ServiceCalendarRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    day_number: int | None = field(
        default=None,
        metadata={
            "name": "DayNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    earliest_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "EarliestTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    day_length: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "DayLength",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class TimebandVersionedChildStructure(DataManagedObjectStructure):
    """
    Type for a TIMEBAND.

    Attributes:
        name: Name of TIMEBAND.
        start_time_or_start_event:
        choice:
    """

    class Meta:
        name = "Timeband_VersionedChildStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_time_or_start_event: XmlTime | TimeOfDayEnumeration | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "StartTime",
                    "type": XmlTime,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "StartEvent",
                    "type": TimeOfDayEnumeration,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    choice: Sequence[XmlTime | TimeOfDayEnumeration | int | XmlDuration] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "EndTime",
                        "type": XmlTime,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                    {
                        "name": "EndEvent",
                        "type": TimeOfDayEnumeration,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                    {
                        "name": "DayOffset",
                        "type": int,
                        "namespace": "http://www.netex.org.uk/netex",
                        "empty_value": "0",
                    },
                    {
                        "name": "Duration",
                        "type": XmlDuration,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                ),
                "max_occurs": 2,
            },
        )
    )


@dataclass(kw_only=True)
class ValidityConditionVersionStructure(DataManagedObjectStructure):
    """
    Types for a VALIDITY CONDITION.

    Attributes:
        name: Name of VALIDITY CONDITION.
        description: Description of VALIDITY CONDITION.
        conditioned_object_ref: Entity to which condition specifically
            attaches.
        with_condition_ref: CONDITION with which this rule is logically
            ANDed.
    """

    class Meta:
        name = "ValidityCondition_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    conditioned_object_ref: VersionOfObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "ConditionedObjectRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    with_condition_ref: ValidityConditionRefStructure | None = field(
        default=None,
        metadata={
            "name": "WithConditionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class AlternativeText(AlternativeTextVersionedChildStructure):
    """
    Alternative Text. +v1.1.

    Attributes:
        extensions:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    extensions: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    validity_conditions_or_valid_between: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alternative_texts: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )


@dataclass(kw_only=True)
class OperatingDay(OperatingDayVersionStructure):
    """
    A day of public transport operation in a specific calendar.

    An OPERATING DAY may last more than 24 hours.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class ValidBetweenVersionStructure(ValidityConditionVersionStructure):
    """
    Type for a Simple VALIDITY CONDITION.

    Attributes:
        from_date: Start date of AVAILABILITY CONDITION.
        to_date: End of AVAILABILITY CONDITION. Date is INCLUSIVE.
    """

    class Meta:
        name = "ValidBetween_VersionStructure"

    from_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "FromDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    to_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ToDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class ValidityCondition(ValidityConditionVersionStructure):
    """
    Condition used in order to characterise a given VERSION of a VERSION
    FRAME.

    A VALIDITY CONDITION consists of a parameter (e.g. date, triggering
    event, etc) and its type of application (e.g. for, from, until, etc.).

    Attributes:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
        id:
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    validity_conditions_or_valid_between: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alternative_texts: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class ValidityRuleParameterVersionStructure(ValidityConditionVersionStructure):
    """
    Type for a VALIDITY PARAMETER.

    Attributes:
        rule_object_ref: Entity on which Rules based - Trigger value is
            taken from it.
        choice:
    """

    class Meta:
        name = "ValidityRuleParameter_VersionStructure"

    rule_object_ref: VersionOfObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "RuleObjectRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    choice: Sequence[
        str
        | RelativeOperatorEnumeration
        | ValidityRuleParameterVersionStructure.AttributeValue
        | ValidityRuleParameterVersionStructure.Method
        | bool
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AttributeName",
                    "type": str,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ComparisonOperator",
                    "type": RelativeOperatorEnumeration,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "AttributeValue",
                    "type": ForwardRef(
                        "ValidityRuleParameterVersionStructure.AttributeValue"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "Method",
                    "type": ForwardRef(
                        "ValidityRuleParameterVersionStructure.Method"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "isValid",
                    "type": bool,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
            "max_occurs": 3,
        },
    )

    @dataclass(kw_only=True)
    class AttributeValue:
        content: object | None = field(
            default=None,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )
        any_attributes: Mapping[str, str] = field(
            default_factory=dict,
            metadata={
                "type": "Attributes",
                "namespace": "##any",
            },
        )

    @dataclass(kw_only=True)
    class Method:
        content: object | None = field(
            default=None,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )
        any_attributes: Mapping[str, str] = field(
            default_factory=dict,
            metadata={
                "type": "Attributes",
                "namespace": "##any",
            },
        )


@dataclass(kw_only=True)
class ValidityTriggerVersionStructure(ValidityConditionVersionStructure):
    """
    Type for a VALIDITY TRIGGER.

    Attributes:
        trigger_object_ref: Entity on which Trigger is based - Trigger
            value is taken from it.
        private_code: DEPRECATED - use privateCodes. -v2.0
    """

    class Meta:
        name = "ValidityTrigger_VersionStructure"

    trigger_object_ref: VersionOfObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "TriggerObjectRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class TimebandsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of TIMEBANDs.
    """

    class Meta:
        name = "timebands_RelStructure"

    timeband_ref_or_timeband: Sequence[
        TimebandRef | TimebandVersionedChildStructure
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TimebandRef",
                    "type": TimebandRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "Timeband",
                    "type": TimebandVersionedChildStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class DayTypeVersionStructure(DataManagedObjectStructure):
    """
    Type for a DAY TYPE.

    Attributes:
        name: Name of DAY TYPE.
        short_name: Short name of DAY TYPE.
        description: Description of DAY TYPE.
        private_code: DEPRECATED - use privateCodes. -v2.0
        earliest_time: Earliest time that day starts.
        day_length: Length of day. Used to work out Latest time that day
            runs to.
        properties: Properties of the DAY TYPE.
        timebands: TIMEBANDs for the DAY TYPE.
    """

    class Meta:
        name = "DayType_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    earliest_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "EarliestTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    day_length: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "DayLength",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    properties: PropertiesOfDayRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    timebands: TimebandsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class ValidBetween(ValidBetweenVersionStructure):
    """
    OPTIMISATION.

    Simple version of a VALIDITY CONDITION. Comprises a simple period. NO
    UNIQUENESS CONSTRAINT.

    Attributes:
        name: Name of VALIDITY CONDITION.
        description: Description of VALIDITY CONDITION.
        conditioned_object_ref: Entity to which condition specifically
            attaches.
        with_condition_ref: CONDITION with which this rule is logically
            ANDed.
        key_list: A list of alternative Key values for an element.
        private_codes: A list of private codes that uniquely identify
            the element. May be used for inter-operating with other
            (legacy) systems. +v2.0
        extensions:
        branding_ref:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    name: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    description: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    conditioned_object_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    with_condition_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    key_list: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    private_codes: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    extensions: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    branding_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    validity_conditions_or_valid_between: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alternative_texts: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )


@dataclass(kw_only=True)
class ValidDuringVersionStructure(ValidBetweenVersionStructure):
    """
    Type for a SIMPLE TIMEBAND AVAILABILITY CONDITION.

    Attributes:
        choice:
        timebands: TIME BANDs for AVAILABILITY CONDITION.
    """

    class Meta:
        name = "ValidDuring_VersionStructure"

    choice: (
        FareDayTypeRef
        | DayTypeRef
        | Sequence[DayOfWeekEnumeration]
        | str
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FareDayTypeRef",
                    "type": FareDayTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DayTypeRef",
                    "type": DayTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DaysOfWeek",
                    "type": Sequence[DayOfWeekEnumeration],
                    "namespace": "http://www.netex.org.uk/netex",
                    "default_factory": list,
                    "tokens": True,
                },
                {
                    "name": "Days",
                    "type": str,
                    "namespace": "http://www.netex.org.uk/netex",
                    "min_length": 7,
                    "max_length": 7,
                    "pattern": r"^(?:([Y | N])*)$",
                },
            ),
        },
    )
    timebands: TimebandsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class ValidityRuleParameter(ValidityRuleParameterVersionStructure):
    """
    A user defined VALIDITY CONDITION used by a rule for selecting
    versions.

    E.g. river level > 1,5 m and bad weather.

    Attributes:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
        id:
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    validity_conditions_or_valid_between: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alternative_texts: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class ValidityTrigger(ValidityTriggerVersionStructure):
    """
    External event defining a VALIDITY CONDITION.

    E.g. exceptional flow of a river, bad weather, Road closure for works.

    Attributes:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
        id:
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    validity_conditions_or_valid_between: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alternative_texts: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class AlternativeTextsRelStructure(StrictContainmentAggregationStructure):
    """
    Type for list of ALTERNATIVE TEXTs.

    Attributes:
        alternative_text: ALTERNATIVE TEXT for a text attribute of
            Element.
    """

    class Meta:
        name = "alternativeTexts_RelStructure"

    alternative_text: Sequence[AlternativeText] = field(
        default_factory=list,
        metadata={
            "name": "AlternativeText",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class OperatingDaysRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of OPERATING DAYs.
    """

    class Meta:
        name = "operatingDays_RelStructure"

    operating_day_ref_or_operating_day: Sequence[
        OperatingDayRef | OperatingDay
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "OperatingDayRef",
                    "type": OperatingDayRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OperatingDay",
                    "type": OperatingDay,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class DayType(DayTypeVersionStructure):
    """
    A type of day characterized by one or more properties which affect
    public transport operation.

    For example: weekday in school holidays.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class FareDayTypeVersionedStructure(DayTypeVersionStructure):
    """
    Type for FARE DAY TYPE.
    """

    class Meta:
        name = "FareDayType_VersionedStructure"


@dataclass(kw_only=True)
class OrganisationDayTypeVersionStructure(DayTypeVersionStructure):
    """
    Type for an ORGANISATION.

    DAY TYPE.
    """

    class Meta:
        name = "OrganisationDayType_VersionStructure"

    is_service_day: bool | None = field(
        default=None,
        metadata={
            "name": "IsServiceDay",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    serviced_organisation_ref: ServicedOrganisationRef | None = field(
        default=None,
        metadata={
            "name": "ServicedOrganisationRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class SimpleAvailabilityCondition(ValidDuringVersionStructure):
    """
    Simple version of an AVAILABILITY CONDITION used in order to
    characterise a given VERSION of a VERSION FRAME.

    Comprises a simple period and DAY TYPE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ValidDuring(ValidDuringVersionStructure):
    """
    OPTIMISATION: Version of an AVAILABILITY CONDITION Comprises a simple
    period and DAY TYPE.

    Attributes:
        key_list: A list of alternative Key values for an element.
        private_codes: A list of private codes that uniquely identify
            the element. May be used for inter-operating with other
            (legacy) systems. +v2.0
        extensions:
        branding_ref:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    key_list: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    private_codes: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    extensions: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    branding_ref: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    validity_conditions_or_valid_between: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alternative_texts: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class FareDayType(FareDayTypeVersionedStructure):
    """
    A type of day used in the fare collection domain, characterized by one
    or more properties which affect the definition of access rights and
    prices in the fare system.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class OrganisationDayType(OrganisationDayTypeVersionStructure):
    """
    DAY TYPE defined as being available on days when ORGANISATION is open
    and requires service.

    Attributes:
        id: Identifier of ORGANISATION DAY TYPE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class DayTypesRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of DAY TYPEs.
    """

    class Meta:
        name = "dayTypes_RelStructure"

    day_type_ref_or_day_type_dummy: Sequence[
        FareDayTypeRef
        | DayTypeRef
        | FareDayType
        | OrganisationDayType
        | DayType
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FareDayTypeRef",
                    "type": FareDayTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DayTypeRef",
                    "type": DayTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FareDayType",
                    "type": FareDayType,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OrganisationDayType",
                    "type": OrganisationDayType,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DayType",
                    "type": DayType,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class AvailabilityConditionVersionStructure(ValidBetweenVersionStructure):
    """
    Type for an AVAILABILITY CONDITION.

    Attributes:
        is_available: Whether condition makes resource available or not
            available. Default is available.
        day_types: DAY TYPEs for AVAILABILITY CONDITION.
        valid_day_bits: For UIC style encoding of day types String of
            bits, one for each day in period: whether valid or not valid
            on the day. Normally there will be a bit for every day
            between start and end date. If bit is missing, assume
            available.
        timebands: TIME BANDs for AVAILABILITY CONDITION.
        operating_days: OPERATING DAYs for AVAILABILITY CONDITION.
    """

    class Meta:
        name = "AvailabilityCondition_VersionStructure"

    is_available: bool | None = field(
        default=None,
        metadata={
            "name": "IsAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    day_types: DayTypesRelStructure | None = field(
        default=None,
        metadata={
            "name": "dayTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    valid_day_bits: str | None = field(
        default=None,
        metadata={
            "name": "ValidDayBits",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    timebands: TimebandsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    operating_days: OperatingDaysRelStructure | None = field(
        default=None,
        metadata={
            "name": "operatingDays",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class AvailabilityCondition(AvailabilityConditionVersionStructure):
    """
    VALIDITY CONDITION stated in terms of DAY TYPES and PROPERTIES OF DAYs.

    Attributes:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
        id:
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    validity_conditions_or_valid_between: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alternative_texts: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class ValidityConditionsRelStructure(ContainmentAggregationStructure):
    """
    A collection of one or more VALIDITY CONDITIONs.
    """

    class Meta:
        name = "validityConditions_RelStructure"

    choice: Sequence[
        AvailabilityConditionRef
        | ValidityRuleParameterRef
        | ValidityTriggerRef
        | ValidityConditionRef
        | ValidBetween
        | SimpleAvailabilityCondition
        | ValidDuring
        | AvailabilityCondition
        | ValidityRuleParameter
        | ValidityTrigger
        | ValidityCondition
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AvailabilityConditionRef",
                    "type": AvailabilityConditionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ValidityRuleParameterRef",
                    "type": ValidityRuleParameterRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ValidityTriggerRef",
                    "type": ValidityTriggerRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ValidityConditionRef",
                    "type": ValidityConditionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ValidBetween",
                    "type": ValidBetween,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SimpleAvailabilityCondition",
                    "type": SimpleAvailabilityCondition,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ValidDuring",
                    "type": ValidDuring,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "AvailabilityCondition",
                    "type": AvailabilityCondition,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ValidityRuleParameter",
                    "type": ValidityRuleParameter,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ValidityTrigger",
                    "type": ValidityTrigger,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ValidityCondition",
                    "type": ValidityCondition,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
