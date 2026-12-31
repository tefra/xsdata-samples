from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.distance_matrix_element import DistanceMatrixElement
from netex.models.distance_matrix_element_ref import DistanceMatrixElementRef
from netex.models.distance_matrix_elements_rel_structure import DistanceMatrixElementsRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_frame import FareFrame
from netex.models.fare_frame_ref import FareFrameRef
from netex.models.fare_prices_in_frame_rel_structure import FarePricesInFrameRelStructure
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_structure_element import FareStructureElement
from netex.models.fare_structure_element_ref import FareStructureElementRef
from netex.models.fare_structure_element_refs_rel_structure import FareStructureElementRefsRelStructure
from netex.models.fare_structure_elements_rel_structure import FareStructureElementsRelStructure
from netex.models.fare_zone import FareZone
from netex.models.frequency_of_use import FrequencyOfUse
from netex.models.frequency_of_use_type_enumeration import FrequencyOfUseTypeEnumeration
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.geographical_interval import GeographicalInterval
from netex.models.geographical_interval_price import GeographicalIntervalPrice
from netex.models.geographical_interval_price_ref import GeographicalIntervalPriceRef
from netex.models.geographical_interval_prices_rel_structure import GeographicalIntervalPricesRelStructure
from netex.models.geographical_interval_ref import GeographicalIntervalRef
from netex.models.geographical_intervals_rel_structure import GeographicalIntervalsRelStructure
from netex.models.geographical_structure_factor import GeographicalStructureFactor
from netex.models.geographical_structure_factor_ref import GeographicalStructureFactorRef
from netex.models.geographical_structure_factors_rel_structure import GeographicalStructureFactorsRelStructure
from netex.models.geographical_unit import GeographicalUnit
from netex.models.geographical_unit_ref import GeographicalUnitRef
from netex.models.geographical_units_rel_structure import GeographicalUnitsRelStructure
from netex.models.interchanging import Interchanging
from netex.models.interval_type_enumeration import IntervalTypeEnumeration
from netex.models.logical_operation_enumeration import LogicalOperationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.network import Network
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.network_ref import NetworkRef
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.price_group_ref import PriceGroupRef
from netex.models.price_unit import PriceUnit
from netex.models.price_unit_ref import PriceUnitRef
from netex.models.price_units_rel_structure import PriceUnitsRelStructure
from netex.models.priceable_object_version_structure import FarePricesRelStructure
from netex.models.priceable_object_version_structure import PriceGroup
from netex.models.priceable_object_version_structure import PriceGroupsRelStructure
from netex.models.pricing_parameter_set import PricingParameterSet
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.round_trip import RoundTrip
from netex.models.round_trip_type_enumeration import RoundTripTypeEnumeration
from netex.models.service_frame import ServiceFrame
from netex.models.service_frame_ref import ServiceFrameRef
from netex.models.tariff import Tariff
from netex.models.tariff_zone_ref import TariffZoneRef
from netex.models.tariff_zone_ref_structure import TariffZoneRefStructure
from netex.models.tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from netex.models.tariff_zones_in_frame_rel_structure import TariffZonesInFrameRelStructure
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.topic_temporal_scope_group_selection_validity_conditions import TopicTemporalScopeGroupSelectionValidityConditions
from netex.models.type_of_access_right_assignment import TypeOfAccessRightAssignment
from netex.models.type_of_access_right_assignment_ref import TypeOfAccessRightAssignmentRef
from netex.models.type_of_concession import TypeOfConcession
from netex.models.type_of_fare_product import TypeOfFareProduct
from netex.models.type_of_fare_product_ref import TypeOfFareProductRef
from netex.models.type_of_tariff import TypeOfTariff
from netex.models.type_of_tariff_ref import TypeOfTariffRef
from netex.models.type_of_travel_document import TypeOfTravelDocument
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.usage_end_enumeration import UsageEndEnumeration
from netex.models.usage_parameters_rel_structure import UsageParametersRelStructure
from netex.models.usage_validity_period import UsageValidityPeriod
from netex.models.validable_element import ValidableElement
from netex.models.validable_element_ref import ValidableElementRef
from netex.models.validable_elements_rel_structure import ValidableElementsRelStructure
from netex.models.validity_parameters_rel_structure import ValidityParametersRelStructure
from netex.models.value_set import ValueSet
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.version_frame_refs_rel_structure import VersionFrameRefsRelStructure
from netex.models.zone_ref_structure import ZoneRefStructure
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
                    choice=TopicTemporalScopeGroupSelectionValidityConditions(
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
                id='myfares:DTA@Nested_Zone',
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
                            id='mybus:DTA@Nested_Zone@network',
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
                            network=Network(
                                id='mybus:DTA',
                                version='any',
                                transport_organisation_ref=OperatorRef(
                                    value='',
                                    version='any',
                                    ref='mybus:DTA'
                                ),
                                tariff_zones=TariffZoneRefsRelStructure(
                                    tariff_zone_ref_dummy=[
                                        TariffZoneRef(
                                            value='',
                                            version='any',
                                            ref='mybus:A'
                                        ),
                                        TariffZoneRef(
                                            value='',
                                            version='any',
                                            ref='mybus:B'
                                        ),
                                        TariffZoneRef(
                                            value='',
                                            version='any',
                                            ref='mybus:C'
                                        ),
                                    ]
                                )
                            ),
                            tariff_zones=TariffZonesInFrameRelStructure(
                                tariff_zone_dummy=[
                                    FareZone(
                                        id='mybus:A',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Alpha ',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'A',
                                            ]
                                        ),
                                        parent_zone_ref=ZoneRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:B'
                                        )
                                    ),
                                    FareZone(
                                        id='mybus:B',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bravo  ',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'B',
                                            ]
                                        ),
                                        parent_zone_ref=ZoneRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:C'
                                        ),
                                        contains=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='mybus:A'
                                                ),
                                            ]
                                        )
                                    ),
                                    FareZone(
                                        id='mybus:C',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Charley  ',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'C',
                                            ]
                                        ),
                                        contains=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='mybus:B'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='myfares:DTA@Nested_Zone@products',
                            version='1.0',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ServiceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='mybus:DTA@Nested_Zone@network'
                                    ),
                                ]
                            ),
                            geographical_units=GeographicalUnitsRelStructure(
                                geographical_unit_ref_or_geographical_unit=[
                                    GeographicalUnit(
                                        id='myfares:gu',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Arbitrary Quantized Unit of Transport Usage - One zone to zone hop',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='myfares:Nested_Zone',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Zonal fares - Nested zones',
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='mybus:DTA'
                                        ),
                                        type_of_tariff_ref=TypeOfTariffRef(
                                            value='',
                                            version='ntx:v1.0',
                                            ref='ntx:zonal'
                                        ),
                                        geographical_unit_ref=GeographicalUnitRef(
                                            value='',
                                            version='any',
                                            ref='myfares:gu'
                                        ),
                                        geographical_intervals=GeographicalIntervalsRelStructure(
                                            geographical_interval_ref_or_geographical_interval=[
                                                GeographicalInterval(
                                                    id='myfares:gi_1zone',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Same zone',
                                                        ]
                                                    ),
                                                    number_of_units=1,
                                                    interval_type=IntervalTypeEnumeration.TARIFF_ZONE,
                                                    prices=GeographicalIntervalPricesRelStructure(
                                                        geographical_interval_price_ref_or_geographical_interval_price_or_cell_ref=[
                                                            GeographicalIntervalPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Nested_Zone@gi_1'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                GeographicalInterval(
                                                    id='myfares:gi_2zone',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Two Zones',
                                                        ]
                                                    ),
                                                    number_of_units=2,
                                                    interval_type=IntervalTypeEnumeration.TARIFF_ZONE,
                                                    prices=GeographicalIntervalPricesRelStructure(
                                                        geographical_interval_price_ref_or_geographical_interval_price_or_cell_ref=[
                                                            GeographicalIntervalPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Nested_Zone@gi_2'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                GeographicalInterval(
                                                    id='myfares:gi_3zone',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Three Zones',
                                                        ]
                                                    ),
                                                    number_of_units=3,
                                                    interval_type=IntervalTypeEnumeration.TARIFF_ZONE,
                                                    prices=GeographicalIntervalPricesRelStructure(
                                                        geographical_interval_price_ref_or_geographical_interval_price_or_cell_ref=[
                                                            GeographicalIntervalPriceRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Nested_Zone@gi_3'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        geographical_structure_factors=GeographicalStructureFactorsRelStructure(
                                            geographical_structure_factor_ref_or_geographical_structure_factor=[
                                                GeographicalStructureFactor(
                                                    id='myfares:1zone',
                                                    version='1.0',
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:gi_1zone'
                                                    ),
                                                    geographical_unit_ref=GeographicalUnitRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:gu'
                                                    )
                                                ),
                                                GeographicalStructureFactor(
                                                    id='myfares:2zone',
                                                    version='1.0',
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:gi_2zone'
                                                    ),
                                                    geographical_unit_ref=GeographicalUnitRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:gu'
                                                    )
                                                ),
                                                GeographicalStructureFactor(
                                                    id='myfares:3zone',
                                                    version='1.0',
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:gi_3zone'
                                                    ),
                                                    geographical_unit_ref=GeographicalUnitRef(
                                                        value='',
                                                        version='any',
                                                        ref='myfares:gu'
                                                    )
                                                ),
                                            ]
                                        ),
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='myfares:Nested_Zone@access',
                                                    version='1.0',
                                                    choice_1=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:A+A'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:A+B'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:A+C'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:B+B'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:B+C'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='',
                                                                version='any',
                                                                ref='myfares:C+C'
                                                            ),
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:Nested_Zone@access',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='ntx:v1.0',
                                                            ref='ntx:can_access'
                                                        ),
                                                        validity_parameter_grouping_type=LogicalOperationEnumeration.XOR,
                                                        validity_parameters=ValidityParametersRelStructure(
                                                            choice=[
                                                                NetworkRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mybus:DTA'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='myfares:Nested_Zone@conditions_of_travel',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'eligible user types',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:Nested_Zone@conditions_of_travel',
                                                        version='1.0',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Conditions of travel',
                                                            ]
                                                        ),
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='ntx:v1.0',
                                                            ref='ntx:condition_of_use'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                RoundTrip(
                                                                    id='myfares:Nested_Zone@conditions_of_travel@direction',
                                                                    version='1.0',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Single Trip',
                                                                        ]
                                                                    ),
                                                                    trip_type=RoundTripTypeEnumeration.SINGLE
                                                                ),
                                                                FrequencyOfUse(
                                                                    id='myfares:Nested_Zone@conditions_of_travel@frequency',
                                                                    version='1.0',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'One trip  ',
                                                                        ]
                                                                    ),
                                                                    frequency_of_use_type=FrequencyOfUseTypeEnumeration.SINGLE,
                                                                    minimal_frequency=1,
                                                                    maximal_frequency=1
                                                                ),
                                                                Interchanging(
                                                                    id='myfares:Nested_Zone@conditions_of_travel@interchanging',
                                                                    version='1.0',
                                                                    can_interchange=True,
                                                                    can_break_journey=False
                                                                ),
                                                                UsageValidityPeriod(
                                                                    id='myfares:Nested_Zone@conditions_of_travel@until',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Valid untile ride complete',
                                                                        ]
                                                                    ),
                                                                    usage_end=UsageEndEnumeration.END_OF_RIDE
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                            ]
                                        ),
                                        distance_matrix_elements=DistanceMatrixElementsRelStructure(
                                            distance_matrix_element_ref_or_distance_matrix_element=[
                                                DistanceMatrixElement(
                                                    id='myfares:A+A',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Alpha to Alpha',
                                                        ]
                                                    ),
                                                    choice=TariffZoneRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:A'
                                                    ),
                                                    choice_1=TariffZoneRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:A'
                                                    ),
                                                    structure_factors=GeographicalStructureFactorsRelStructure(
                                                        geographical_structure_factor_ref_or_geographical_structure_factor=[
                                                            GeographicalStructureFactorRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:1zone'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                DistanceMatrixElement(
                                                    id='myfares:A+B',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Alpha to Bravo',
                                                        ]
                                                    ),
                                                    choice=TariffZoneRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:A'
                                                    ),
                                                    choice_1=TariffZoneRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:B'
                                                    ),
                                                    structure_factors=GeographicalStructureFactorsRelStructure(
                                                        geographical_structure_factor_ref_or_geographical_structure_factor=[
                                                            GeographicalStructureFactorRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:2zone'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                DistanceMatrixElement(
                                                    id='myfares:A+C',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Alpha to Charley',
                                                        ]
                                                    ),
                                                    choice=TariffZoneRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:A'
                                                    ),
                                                    choice_1=TariffZoneRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:C'
                                                    ),
                                                    structure_factors=GeographicalStructureFactorsRelStructure(
                                                        geographical_structure_factor_ref_or_geographical_structure_factor=[
                                                            GeographicalStructureFactorRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:3zone'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                DistanceMatrixElement(
                                                    id='myfares:B+B',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Bravo to Charley',
                                                        ]
                                                    ),
                                                    choice=TariffZoneRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:B'
                                                    ),
                                                    choice_1=TariffZoneRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:B'
                                                    ),
                                                    structure_factors=GeographicalStructureFactorsRelStructure(
                                                        geographical_structure_factor_ref_or_geographical_structure_factor=[
                                                            GeographicalStructureFactorRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:1zone'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                DistanceMatrixElement(
                                                    id='myfares:B+C',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Bravo to Charley',
                                                        ]
                                                    ),
                                                    choice=TariffZoneRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:B'
                                                    ),
                                                    choice_1=TariffZoneRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:C'
                                                    ),
                                                    structure_factors=GeographicalStructureFactorsRelStructure(
                                                        geographical_structure_factor_ref_or_geographical_structure_factor=[
                                                            GeographicalStructureFactorRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:2zone'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                DistanceMatrixElement(
                                                    id='myfares:C+C',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Charley to Charley',
                                                        ]
                                                    ),
                                                    choice=TariffZoneRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:C'
                                                    ),
                                                    choice_1=TariffZoneRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:C'
                                                    ),
                                                    structure_factors=GeographicalStructureFactorsRelStructure(
                                                        geographical_structure_factor_ref_or_geographical_structure_factor=[
                                                            GeographicalStructureFactorRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:1zone'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        price_groups=PriceGroupsRelStructure(
                                            price_group_ref_or_price_group=[
                                                PriceGroupRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='myfares:DTA@Nested_Zone'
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
                                                'Zone passes',
                                            ]
                                        ),
                                        type_of_fare_product_ref_or_types_of_fare_product=TypeOfFareProductRef(
                                            value='',
                                            version='ntx:v1.0',
                                            ref='ntx:trip'
                                        ),
                                        organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='mybus:DTA'
                                        ),
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='myfares:Single_trip@travel',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Single  ride',
                                                        ]
                                                    ),
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Nested_Zone@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:Nested_Zone@conditions_of_travel'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='myfares:Single_trip@travel',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'First ride',
                                                        ]
                                                    ),
                                                    order=1,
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
                            id='myfares:DTA@Nested_Zone@prices',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'Prices for unit zone ',
                                ]
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    FareFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='myfares:DTA@Nested_Zone@products'
                                    ),
                                ]
                            ),
                            pricing_parameter_set=PricingParameterSet(
                                id='myfares:DTA@Nested_Zone@pp',
                                version='any',
                                price_unit_ref=PriceUnitRef(
                                    value='',
                                    version='any',
                                    ref='myfares:1Zone'
                                ),
                                price_units=PriceUnitsRelStructure(
                                    price_unit_ref_or_price_unit=[
                                        PriceUnit(
                                            id='myfares:1Zone',
                                            version='any',
                                            name=MultilingualString(
                                                content=[
                                                    'Arbitrary Quanitized Unit of Transport Usage -  ',
                                                ]
                                            )
                                        ),
                                    ]
                                )
                            ),
                            price_groups=FarePricesInFrameRelStructure(
                                price_group=[
                                    PriceGroup(
                                        id='myfares:DTA@Nested_Zone',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Unit fare zones',
                                            ]
                                        ),
                                        members=FarePricesRelStructure(
                                            fare_price_ref_or_cell_ref_dummy_or_fare_price_dummy=[
                                                GeographicalIntervalPrice(
                                                    id='myfares:Nested_Zone@gi_1',
                                                    version='1.0',
                                                    amount=Decimal('1.00'),
                                                    units=Decimal(1),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:gi_1zone'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='myfares:Nested_Zone@gi_2',
                                                    version='1.0',
                                                    amount=Decimal('1.50'),
                                                    units=Decimal(2),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:gi_2zone'
                                                    )
                                                ),
                                                GeographicalIntervalPrice(
                                                    id='myfares:Nested_Zone@gi_3',
                                                    version='1.0',
                                                    amount=Decimal('3.00'),
                                                    units=Decimal(3),
                                                    geographical_interval_ref=GeographicalIntervalRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='myfares:gi_3zone'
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
                                        id='myfares:Types_of_TravelDocument',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Types of concession',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfTravelDocument(
                                                    id='myfares:printed_ticket',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Paper ticket',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTravelDocument(
                                                    id='myfares:mobile_app',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Mobile app',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_TRAVEL_DOCUMENT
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
                                        version='any',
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
