from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_frame import FareFrame
from netex.models.fare_frame_ref import FareFrameRef
from netex.models.fare_point_in_pattern import FarePointInPattern
from netex.models.fare_points_in_pattern_rel_structure import FarePointsInPatternRelStructure
from netex.models.fare_prices_in_frame_rel_structure import FarePricesInFrameRelStructure
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_series_in_frame_rel_structure import FareSeriesInFrameRelStructure
from netex.models.fare_structure_element import FareStructureElement
from netex.models.fare_structure_element_ref import FareStructureElementRef
from netex.models.fare_structure_element_refs_rel_structure import FareStructureElementRefsRelStructure
from netex.models.fare_structure_elements_rel_structure import FareStructureElementsRelStructure
from netex.models.frequency_of_use import FrequencyOfUse
from netex.models.frequency_of_use_type_enumeration import FrequencyOfUseTypeEnumeration
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.geographical_interval import GeographicalInterval
from netex.models.geographical_interval_price import GeographicalIntervalPrice
from netex.models.geographical_interval_ref import GeographicalIntervalRef
from netex.models.geographical_intervals_rel_structure import GeographicalIntervalsRelStructure
from netex.models.geographical_unit import GeographicalUnit
from netex.models.geographical_unit_ref import GeographicalUnitRef
from netex.models.geographical_units_rel_structure import GeographicalUnitsRelStructure
from netex.models.interchanging import Interchanging
from netex.models.interval_type_enumeration import IntervalTypeEnumeration
from netex.models.line import Line
from netex.models.line_ref import LineRef
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.location_structure_2 import LocationStructure2
from netex.models.logical_operation_enumeration import LogicalOperationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.priceable_object_version_structure import FarePricesRelStructure
from netex.models.priceable_object_version_structure import PriceGroup
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.round_trip import RoundTrip
from netex.models.round_trip_type_enumeration import RoundTripTypeEnumeration
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.series_constraint import SeriesConstraint
from netex.models.series_constraint_ref import SeriesConstraintRef
from netex.models.series_presentation_enumeration import SeriesPresentationEnumeration
from netex.models.service_frame import ServiceFrame
from netex.models.service_frame_ref import ServiceFrameRef
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.tariff import Tariff
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.timing_point_status_enumeration import TimingPointStatusEnumeration
from netex.models.type_of_access_right_assignment import TypeOfAccessRightAssignment
from netex.models.type_of_access_right_assignment_ref import TypeOfAccessRightAssignmentRef
from netex.models.type_of_concession import TypeOfConcession
from netex.models.type_of_fare_product import TypeOfFareProduct
from netex.models.type_of_fare_product_ref import TypeOfFareProductRef
from netex.models.type_of_tariff import TypeOfTariff
from netex.models.type_of_tariff_ref import TypeOfTariffRef
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.usage_parameters_rel_structure import UsageParametersRelStructure
from netex.models.validable_element import ValidableElement
from netex.models.validable_element_ref import ValidableElementRef
from netex.models.validable_elements_rel_structure import ValidableElementsRelStructure
from netex.models.validity_parameters_rel_structure import ValidityParametersRelStructure
from netex.models.value_set import ValueSet
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.version_frame_refs_rel_structure import VersionFrameRefsRelStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2010, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2010, 12, 17, 9, 30, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        ),
        topics=PublicationRequestStructure.Topics(
            network_frame_topic=[
                NetworkFrameTopicStructure(
                    choice=NetworkFrameTopicStructure.SelectionValidityConditions(
                        validity_condition_dummy=[
                            AvailabilityCondition(
                                id='hde:range',
                                version='any',
                                from_date=XmlDateTime(2011, 1, 1, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                    choice_1=[
                        FareFrameRef(
                            value='REQUEST',
                            ref='myfares:any'
                        ),
                    ]
                ),
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P1M"),
    description=MultilingualString(
        content=[
            'Example  of simple point to point fares',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='myfares:DTA@Fare_Stage',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            ValidBetween(
                                from_date=XmlDateTime(2011, 1, 1, 0, 0, 0, 0, 0),
                                to_date=XmlDateTime(2011, 7, 1, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                ],
                version='1.0',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='mybus',
                            xmlns='mybus',
                            xmlns_url='http://www.mybuses.eu/stuff',
                            description=MultilingualString(
                                content=[
                                    'My buses',
                                ]
                            )
                        ),
                        Codespace(
                            id='myfares',
                            xmlns='myfares',
                            xmlns_url='http://www.myfares.com/fares',
                            description=MultilingualString(
                                content=[
                                    'Fare data',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='myfares'
                    ),
                    default_currency='EUR'
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceFrame(
                            id='mybus:DTA@Fare_Stage@network',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'Stops for Fare network ',
                                ]
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='mybus:DTA@Common_Resources'
                                    ),
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='mybus:line_5',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Line 5',
                                            ]
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            version='1.0',
                                            ref='mybus:DTA'
                                        )
                                    ),
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='mybus:SSP_001',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Alpha & Castle',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.0000'),
                                            latitude=Decimal('0.1000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Alpha',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='ALPH'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bravo Street',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.2000'),
                                            latitude=Decimal('0.2000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Bravo',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='BRAV'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_077',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Charley Crescent',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.3000'),
                                            latitude=Decimal('0.3000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Charley',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='CHAS'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_078',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Delta Force',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.4000'),
                                            latitude=Decimal('0.4000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Delta',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='DELTA'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_101',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Echo Chambers ',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.3000'),
                                            latitude=Decimal('0.3000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Echo',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='ECHO'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_102',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Foxtrot Tango',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.5000'),
                                            latitude=Decimal('0.5000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Foxtrot',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='FOXTROT'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_103',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Golf Course ',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.6000'),
                                            latitude=Decimal('0.6000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Golf',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='GOLF'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_104',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Hotel Bristol ',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.7000'),
                                            latitude=Decimal('0.7000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Hotel',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='HOTEL'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='myfares:DTA@Fare_Stage@products',
                            version='1.0',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ServiceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='mybus:DTA@Fare_Stage@network'
                                    ),
                                ]
                            ),
                            series_constraints=FareSeriesInFrameRelStructure(
                                series_constraint=[
                                    SeriesConstraint(
                                        id='myfares:Line_5-1',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Line 1 normal service: fare stages ',
                                            ]
                                        ),
                                        fare_points_in_pattern=[
                                            FarePointsInPatternRelStructure(
                                                fare_point_in_pattern_ref_or_fare_point_in_pattern=[
                                                    FarePointInPattern(
                                                        id='myfares:Line_5-1',
                                                        version='1.0',
                                                        choice_1=ScheduledStopPointRef(
                                                            value='Alpha',
                                                            version='any',
                                                            ref='mybus:SSP_001'
                                                        )
                                                    ),
                                                    FarePointInPattern(
                                                        id='myfares:Line_5-2',
                                                        version='1.0',
                                                        choice_1=ScheduledStopPointRef(
                                                            value='Bravo',
                                                            version='any',
                                                            ref='mybus:SSP_002'
                                                        )
                                                    ),
                                                    FarePointInPattern(
                                                        id='myfares:Line_5-3',
                                                        version='1.0',
                                                        choice_1=ScheduledStopPointRef(
                                                            value='Charley',
                                                            version='any',
                                                            ref='mybus:SSP_077'
                                                        ),
                                                        presentation_position=SeriesPresentationEnumeration.REQUIRED
                                                    ),
                                                    FarePointInPattern(
                                                        id='myfares:Line_5-4',
                                                        version='1.0',
                                                        choice_1=ScheduledStopPointRef(
                                                            value='Delta',
                                                            version='any',
                                                            ref='mybus:SSP_078'
                                                        )
                                                    ),
                                                    FarePointInPattern(
                                                        id='myfares:Line_5-5',
                                                        version='1.0',
                                                        choice_1=ScheduledStopPointRef(
                                                            value='Echo',
                                                            version='any',
                                                            ref='mybus:SSP_101'
                                                        )
                                                    ),
                                                    FarePointInPattern(
                                                        id='myfares:Line_5-6',
                                                        version='1.0',
                                                        choice_1=ScheduledStopPointRef(
                                                            value='Foxtrot',
                                                            version='any',
                                                            ref='mybus:SSP_102'
                                                        ),
                                                        presentation_position=SeriesPresentationEnumeration.REQUIRED
                                                    ),
                                                    FarePointInPattern(
                                                        id='myfares:Line_5-7',
                                                        version='1.0',
                                                        choice_1=ScheduledStopPointRef(
                                                            value='Golf',
                                                            version='any',
                                                            ref='mybus:SSP_103'
                                                        )
                                                    ),
                                                    FarePointInPattern(
                                                        id='myfares:Line_5-8',
                                                        version='1.0',
                                                        choice_1=ScheduledStopPointRef(
                                                            value='Hotel',
                                                            version='any',
                                                            ref='mybus:SSP_104'
                                                        )
                                                    ),
                                                ]
                                            ),
                                        ]
                                    ),
                                ]
                            ),
                            geographical_units=GeographicalUnitsRelStructure(
                                geographical_unit_ref_or_geographical_unit=[
                                    GeographicalUnit(
                                        id='myfares:1click',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Arbitrary Quantized Unit of Transport Usage',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='myfares:Stage',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Unit distance fare.',
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='1.0',
                                            ref='mybus:DTA'
                                        ),
                                        type_of_tariff_ref=TypeOfTariffRef(
                                            value='',
                                            version='ntx:v1.0',
                                            ref='ntx:section'
                                        ),
                                        geographical_unit_ref=GeographicalUnitRef(
                                            value='',
                                            version='any',
                                            ref='myfares:1click'
                                        ),
                                        geographical_intervals=GeographicalIntervalsRelStructure(
                                            geographical_interval_ref_or_geographical_interval=[
                                                GeographicalInterval(
                                                    id='myfares:Stage@gi_1',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'One Click',
                                                        ]
                                                    ),
                                                    start_geographical_value=Decimal(1),
                                                    end_geographical_value=Decimal(1),
                                                    number_of_units=1,
                                                    interval_type=IntervalTypeEnumeration.SECTION,
                                                    geographical_unit_ref=GeographicalUnitRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:1click'
                                                    )
                                                ),
                                                GeographicalInterval(
                                                    id='myfares:Stage@gi_2',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Two Clicks',
                                                        ]
                                                    ),
                                                    start_geographical_value=Decimal(1),
                                                    end_geographical_value=Decimal(2),
                                                    number_of_units=2,
                                                    interval_type=IntervalTypeEnumeration.SECTION,
                                                    geographical_unit_ref=GeographicalUnitRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:1click'
                                                    )
                                                ),
                                                GeographicalInterval(
                                                    id='myfares:Stage@gi_3',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Two Clicks',
                                                        ]
                                                    ),
                                                    start_geographical_value=Decimal(1),
                                                    end_geographical_value=Decimal(3),
                                                    number_of_units=3,
                                                    interval_type=IntervalTypeEnumeration.SECTION,
                                                    geographical_unit_ref=GeographicalUnitRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:1click'
                                                    )
                                                ),
                                            ]
                                        ),
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='myfares:Stage@access',
                                                    version='1.0',
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:Tz2z@access-1',
                                                        version='1.0',
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='ntx:v1.0',
                                                            ref='ntx:can_access'
                                                        ),
                                                        validity_parameter_grouping_type=LogicalOperationEnumeration.XOR,
                                                        validity_parameters=ValidityParametersRelStructure(
                                                            line_ref=[
                                                                LineRef(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='mybus:line_5'
                                                                ),
                                                            ],
                                                            series_constraint_ref=[
                                                                SeriesConstraintRef(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='myfares:Line_5-1'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='myfares:Stage@conditions_of_travel',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'eligible user types',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:Stage@conditions_of_travel-1',
                                                        version='1.0',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Conditions of travel',
                                                            ]
                                                        ),
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='ntx:v1.0',
                                                            ref='ntx:condition_of_use'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                RoundTrip(
                                                                    id='myfares:Stage@conditions_of_travel@trip',
                                                                    version='1.0',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Single Trip',
                                                                        ]
                                                                    ),
                                                                    trip_type=RoundTripTypeEnumeration.SINGLE
                                                                ),
                                                                FrequencyOfUse(
                                                                    id='myfares:Stage@conditions_of_travel@frequency',
                                                                    version='1.0',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'One trip no transfers',
                                                                        ]
                                                                    ),
                                                                    frequency_of_use_type=FrequencyOfUseTypeEnumeration.SINGLE,
                                                                    maximal_frequency=1
                                                                ),
                                                                Interchanging(
                                                                    id='myfares:Stage@conditions_of_travel@interchanging',
                                                                    version='1.0',
                                                                    maximum_number_of_interchanges=0
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_products=FareProductsInFrameRelStructure(
                                fare_product_dummy=[
                                    PreassignedFareProduct(
                                        id='myfares:Single_trip',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Point  to Point  fare',
                                            ]
                                        ),
                                        type_of_fare_product_ref_or_types_of_fare_product=TypeOfFareProductRef(
                                            value='',
                                            version='ntx:v1.0',
                                            ref='ntx:trip'
                                        ),
                                        organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=OperatorRef(
                                            value='',
                                            version='1.0',
                                            ref='mybus:DTA'
                                        ),
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='myfares:Single_trip@travel',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Single  Trip',
                                                        ]
                                                    ),
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Stage@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Stage@conditions_of_travel'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='myfares:Single_trip@travel-1',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'First ride',
                                                        ]
                                                    ),
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Single_trip@travel'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='myfares:DTA@Fare_Stage@prices',
                            version='1.0',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    FareFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='myfares:DTA@Fare_Stage@products'
                                    ),
                                ]
                            ),
                            price_groups=FarePricesInFrameRelStructure(
                                price_group=[
                                    PriceGroup(
                                        id='myfares:Unit DIstance',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Fare Prices  - Standard',
                                            ]
                                        ),
                                        members=FarePricesRelStructure(
                                            fare_price_ref_or_cell_ref_dummy_or_fare_price_dummy=[
                                                GeographicalIntervalPrice(
                                                    id='myfares:Stage@gi_1',
                                                    version='1.0',
                                                    amount=Decimal('1.50'),
                                                    units=Decimal(1),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Stage@gi_1'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='myfares:Stage@gi_2',
                                                    version='1.0',
                                                    amount=Decimal('2.50'),
                                                    units=Decimal(2),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Stage@gi_2'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='myfares:Stage@gi_3',
                                                    version='1.0',
                                                    amount=Decimal('4.00'),
                                                    units=Decimal(3),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:Stage@gi_3'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='mybus:DTA@Common_Resources',
                            version='1.0',
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='ntx',
                                        xmlns='ntx',
                                        xmlns_url='http://netex.org.uk/',
                                        description=MultilingualString(
                                            content=[
                                                'Netex built in value',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    ValueSet(
                                        id='ntx:Types_of_Tariff',
                                        version='ntx:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Tariff',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfTariff(
                                                    id='ntx:Distance_kilometers',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Kilometer Distance Kilometers',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:flat',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Flat',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:point_to_point',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Point to point',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:zone_to_zone',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Zone to Zone',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:zonal',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Zonal',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:unit_distance',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Unit distance (count of stops, sections, zones)',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:section',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Section',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:banded',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Section',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:stored_value',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Stored value',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:discount',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Discount value',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:multitrip',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Multitrip carnet',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='ntx:identity_card',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'SIdentity',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_TARIFF
                                    ),
                                    ValueSet(
                                        id='ntx:Types_of_FareProduct',
                                        version='ntx:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Fare Product',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFareProduct(
                                                    id='ntx:trip',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Trip product',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='ntx:multi_trip',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Multitrip / carnet  product',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='ntx:period_pass',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Peroid pass product',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='ntx:day_pass',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Day pass product',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='ntx:discount_card',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Discount  product',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FARE_PRODUCT
                                    ),
                                    ValueSet(
                                        id='myfares:Types_of_Concession',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of concession',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfConcession(
                                                    id='myfares:adult',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Adult',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='myfares:child',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Student',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_CONCESSION
                                    ),
                                    ValueSet(
                                        id='ntx:Types_of_AccessRightAssignment',
                                        version='ntx:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Access Right Assignment',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfAccessRightAssignment(
                                                    id='ntx:eligible',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Eligible for a product or discount',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='ntx:can_access',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Grants access rights to use or travel on',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='ntx:condition_of_use',
                                                    version='ntx:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Defines a condition or restriction on use',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_ACCESS_RIGHT_ASSIGNMENT
                                    ),
                                ]
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='mybus:DTA',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Demo Transit Authority',
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
