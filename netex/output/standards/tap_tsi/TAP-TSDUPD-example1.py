from decimal import Decimal
from netex.models.accessibility_assessment import AccessibilityAssessment
from netex.models.accessibility_limitation import AccessibilityLimitation
from netex.models.accessibility_limitations_rel_structure import AccessibilityLimitationsRelStructure
from netex.models.all_modes_enumeration import AllModesEnumeration
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.alternative_name import AlternativeName
from netex.models.alternative_names_rel_structure import AlternativeNamesRelStructure
from netex.models.assistance_facility_enumeration import AssistanceFacilityEnumeration
from netex.models.assistance_facility_list import AssistanceFacilityList
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.connection import Connection
from netex.models.connection_end_structure import ConnectionEndStructure
from netex.models.country_ref import CountryRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.default_connection import DefaultConnection
from netex.models.default_connection_end_structure import DefaultConnectionEndStructure
from netex.models.direction import Direction
from netex.models.direction_ref import DirectionRef
from netex.models.directions_in_frame_rel_structure import DirectionsInFrameRelStructure
from netex.models.empty_type_2 import EmptyType2
from netex.models.entity_in_version_structure import AlternativeText
from netex.models.entity_in_version_structure import AlternativeTextsRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.interchange_rule import InterchangeRule
from netex.models.interchange_rule_parameter_structure import InterchangeRuleParameterStructure
from netex.models.interchange_rules_in_frame_rel_structure import InterchangeRulesInFrameRelStructure
from netex.models.limitation_status_enumeration import LimitationStatusEnumeration
from netex.models.line_in_direction_ref import LineInDirectionRef
from netex.models.lines_in_direction_refs_rel_structure import LinesInDirectionRefsRelStructure
from netex.models.locale import Locale
from netex.models.location_structure_2 import LocationStructure2
from netex.models.mobility_facility_enumeration import MobilityFacilityEnumeration
from netex.models.mobility_facility_list import MobilityFacilityList
from netex.models.multilingual_string import MultilingualString
from netex.models.name_type_enumeration import NameTypeEnumeration
from netex.models.operator_ref import OperatorRef
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_stop_assignment import PassengerStopAssignment
from netex.models.point_refs_rel_structure import PointRefsRelStructure
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_connection import SiteConnection
from netex.models.site_connection_end_structure import SiteConnectionEndStructure
from netex.models.site_facility_set import SiteFacilitySet
from netex.models.site_facility_sets_rel_structure import SiteFacilitySetsRelStructure
from netex.models.site_frame import SiteFrame
from netex.models.stop_assignments_in_frame_rel_structure import StopAssignmentsInFrameRelStructure
from netex.models.stop_place import StopPlace
from netex.models.stop_place_ref import StopPlaceRef
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.tariff_zone import TariffZone
from netex.models.tariff_zone_ref import TariffZoneRef
from netex.models.tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from netex.models.tariff_zones_in_frame_rel_structure import TariffZonesInFrameRelStructure
from netex.models.timetable_frame import TimetableFrame
from netex.models.topographic_place import TopographicPlace
from netex.models.topographic_place_descriptor_versioned_child_structure import TopographicPlaceDescriptorVersionedChildStructure
from netex.models.topographic_place_ref import TopographicPlaceRef
from netex.models.topographic_places_in_frame_rel_structure import TopographicPlacesInFrameRelStructure
from netex.models.transfer_duration_structure import TransferDurationStructure
from netex.models.transfers_in_frame_rel_structure import TransfersInFrameRelStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.wheelchair_access import WheelchairAccess
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2022, 12, 17, 9, 30, 46, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2022, 12, 17, 9, 30, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        )
    ),
    description=MultilingualString(
        content=[
            'UIC Location data example',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='TSDUPD-example',
                version='1',
                description=MultilingualString(
                    content=[
                        'Draft example to map a TSDUPD location data set into NeTEx.',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='op_cs',
                            xmlns='op',
                            xmlns_url='http://www.operator.gr/',
                            description=MultilingualString(
                                content=[
                                    "Operator's data - specific to operator",
                                ]
                            )
                        ),
                        Codespace(
                            id='uic_cs',
                            xmlns='uic',
                            xmlns_url='http://www.uic.org/',
                            description=MultilingualString(
                                content=[
                                    'UIC stop  and RU/operator data - standardised across companies',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='op_cs'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        SiteFrame(
                            id='TSDUPD-example',
                            version='any',
                            topographic_places=TopographicPlacesInFrameRelStructure(
                                topographic_place=[
                                    TopographicPlace(
                                        id='gr@piraeus’',
                                        version='1',
                                        descriptor=TopographicPlaceDescriptorVersionedChildStructure(
                                            name=MultilingualString(
                                                content=[
                                                    'Piraeus',
                                                ]
                                            )
                                        )
                                    ),
                                ]
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='uic:007300101',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='uic:007300101',
                                                        version='any',
                                                        from_date=XmlDateTime(2021, 8, 12, 12, 0, 0),
                                                        to_date=XmlDateTime(2999, 12, 31, 12, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Piraeus',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Piraeus',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('23.3833'),
                                                latitude=Decimal('37.5656')
                                            )
                                        ),
                                        accessibility_assessment=AccessibilityAssessment(
                                            id='uic:007300101',
                                            version='any',
                                            mobility_impaired_access=LimitationStatusEnumeration.TRUE,
                                            limitations=AccessibilityLimitationsRelStructure(
                                                accessibility_limitation=AccessibilityLimitation(
                                                    id='uic:007300101',
                                                    version='any',
                                                    wheelchair_access=WheelchairAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    )
                                                )
                                            )
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    id='uic:6000036_fr',
                                                    version='any',
                                                    lang='fr',
                                                    name_type=NameTypeEnumeration.TRANSLATION,
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'Pir_Frenc',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    id='uic:6000036_it',
                                                    version='any',
                                                    lang='it',
                                                    name_type=NameTypeEnumeration.TRANSLATION,
                                                    name=MultilingualString(
                                                        lang='it',
                                                        content=[
                                                            'Pir_Italian’--',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        facilities=SiteFacilitySetsRelStructure(
                                            site_facility_set_ref_or_site_facility_set=[
                                                SiteFacilitySet(
                                                    id='uic:007300101',
                                                    version='any',
                                                    assistance_facility_list=AssistanceFacilityList(
                                                        value=[
                                                            AssistanceFacilityEnumeration.WHEELCHAIR_USE,
                                                            AssistanceFacilityEnumeration.BOARDING_ASSISTANCE,
                                                        ]
                                                    ),
                                                    mobility_facility_list=MobilityFacilityList(
                                                        value=[
                                                            MobilityFacilityEnumeration.SUITABLE_FOR_HEAVILIY_DISABLED,
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                            value='Added info to   into Place ',
                                            version='1',
                                            ref='gr@piraeus’'
                                        ),
                                        locale=Locale(
                                            time_zone_offset=Decimal(1)
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            ref='uic:0073',
                                            version_ref='EXTERNAL'
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        stop_place_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='TSDUPD-example',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Location / STation TSDUPD example ',
                                ]
                            ),
                            directions=DirectionsInFrameRelStructure(
                                direction=[
                                    Direction(
                                        id='54',
                                        version='uic'
                                    ),
                                    Direction(
                                        id='68',
                                        version='uic'
                                    ),
                                    Direction(
                                        id='84',
                                        version='uic'
                                    ),
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='uic:007300101',
                                        alternative_texts=AlternativeTextsRelStructure(
                                            alternative_text=[
                                                AlternativeText(
                                                    id='uic:007300101',
                                                    version='any',
                                                    text=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'Pir_French',
                                                        ]
                                                    ),
                                                    attribute_name='Name',
                                                    use_for_language='fr',
                                                    order=1
                                                ),
                                                AlternativeText(
                                                    id='uic:007300101',
                                                    version='any',
                                                    text=MultilingualString(
                                                        lang='it',
                                                        content=[
                                                            'Pir_Italian',
                                                        ]
                                                    ),
                                                    attribute_name='Name',
                                                    use_for_language='it',
                                                    order=2
                                                ),
                                            ]
                                        ),
                                        version='any',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Piraeus',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('23.3833'),
                                            latitude=Decimal('37.5656')
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:007300101_tariff'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Piraeus',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='PIR'
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.GR
                                        )
                                    ),
                                ]
                            ),
                            connections=TransfersInFrameRelStructure(
                                transfer=[
                                    SiteConnection(
                                        id='007300101',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Default internal transfer duration for Piraeus',
                                            ]
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT5M")
                                        ),
                                        both_ways=True,
                                        from_value=SiteConnectionEndStructure(
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='uic:007300101'
                                            )
                                        ),
                                        to=SiteConnectionEndStructure(
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='uic:007300101'
                                            )
                                        )
                                    ),
                                    DefaultConnection(
                                        id='007300101@intercity_rail',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Default internal transfer duration for Piraeus for intercity',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'CHECK - MAY BE WRONG INTERPRETATION: SEE INTERACHNAGE RULE ',
                                            ]
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT8M")
                                        ),
                                        both_ways=True,
                                        from_value=DefaultConnectionEndStructure(
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL
                                        ),
                                        to=DefaultConnectionEndStructure(
                                            transport_mode=AllPublicTransportModesEnumeration.INTERCITY_RAIL
                                        )
                                    ),
                                    DefaultConnection(
                                        id='007300101@urban_rail',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Default internal transfer duration for   for intercity',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'CHECK - MAY BE WRONG INTERPRETATION',
                                            ]
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT7M")
                                        ),
                                        both_ways=True,
                                        from_value=DefaultConnectionEndStructure(
                                            transport_mode=AllPublicTransportModesEnumeration.ALL
                                        ),
                                        to=DefaultConnectionEndStructure(
                                            transport_mode=AllPublicTransportModesEnumeration.URBAN_RAIL
                                        )
                                    ),
                                    Connection(
                                        id='007300101+007350001’',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '  Possibility of transfer and duration for from  Piraeus to other stop  007350001’',
                                            ]
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT8M")
                                        ),
                                        both_ways=True,
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='uic:007300101'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                ref='uic:007350001’',
                                                version_ref='EXTERNAL'
                                            )
                                        )
                                    ),
                                ]
                            ),
                            tariff_zones=TariffZonesInFrameRelStructure(
                                tariff_zone_dummy=[
                                    TariffZone(
                                        id='uic:007300101_tariff',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                ' Piraeus Tariff Zone',
                                            ]
                                        ),
                                        members=PointRefsRelStructure(
                                            choice=[
                                                ScheduledStopPointRef(
                                                    value='Piraeus',
                                                    version='any',
                                                    ref='uic:007300101'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            stop_assignments=StopAssignmentsInFrameRelStructure(
                                stop_assignment_or_passenger_boarding_position_assignment_dummy=[
                                    PassengerStopAssignment(
                                        id='uic:007300101',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Piraeus',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Assign Timetable Station to Physical station. ',
                                            ]
                                        ),
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='uic:007300101'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='uic:007300101'
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='TSDUPD-example',
                            version='any',
                            interchange_rules=InterchangeRulesInFrameRelStructure(
                                interchange_rule=[
                                    InterchangeRule(
                                        id='007300101@54',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Transfer to service type  54',
                                            ]
                                        ),
                                        minimum_transfer_time=XmlDuration("PT8M"),
                                        distributor_filter=InterchangeRuleParameterStructure(
                                            operator_ref=OperatorRef(
                                                value='',
                                                ref='uic:54',
                                                version_ref='EXTERNAL'
                                            ),
                                            all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                LinesInDirectionRefsRelStructure(
                                                    line_in_direction_ref_or_allowed_line_direction_ref=[
                                                        LineInDirectionRef(
                                                            direction_ref=DirectionRef(
                                                                value='',
                                                                version='uic',
                                                                ref='54'
                                                            )
                                                        ),
                                                    ]
                                                ),
                                            ],
                                            scheduled_stop_point_ref=ScheduledStopPointRef(
                                                value='',
                                                version='any',
                                                ref='uic:007300101'
                                            )
                                        )
                                    ),
                                    InterchangeRule(
                                        id='007300101@any+1073’',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Transfer to operator 1073 ',
                                            ]
                                        ),
                                        minimum_transfer_time=XmlDuration("PT6M"),
                                        distributor_filter=InterchangeRuleParameterStructure(
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                            operator_ref=OperatorRef(
                                                value='',
                                                ref='uic:1073',
                                                version_ref='EXTERNAL'
                                            ),
                                            all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                EmptyType2.VALUE,
                                            ],
                                            scheduled_stop_point_ref=ScheduledStopPointRef(
                                                value='',
                                                version='any',
                                                ref='uic:007300101'
                                            )
                                        )
                                    ),
                                    InterchangeRule(
                                        id='007300101@1073+any',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Transfer from operator 1073 ',
                                            ]
                                        ),
                                        minimum_transfer_time=XmlDuration("PT5M"),
                                        feeder_filter=InterchangeRuleParameterStructure(
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                            operator_ref=OperatorRef(
                                                value='',
                                                ref='uic:1073',
                                                version_ref='EXTERNAL'
                                            ),
                                            all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                EmptyType2.VALUE,
                                            ],
                                            scheduled_stop_point_ref=ScheduledStopPointRef(
                                                value='',
                                                version='any',
                                                ref='uic:007300101'
                                            )
                                        )
                                    ),
                                    InterchangeRule(
                                        id='007300101@1073+1180',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Transfer between operator 1073  and operator 1180',
                                            ]
                                        ),
                                        minimum_transfer_time=XmlDuration("PT9M"),
                                        feeder_filter=InterchangeRuleParameterStructure(
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                            operator_ref=OperatorRef(
                                                value='',
                                                ref='uic:1073',
                                                version_ref='EXTERNAL'
                                            ),
                                            all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                LineInDirectionRef(
                                                    direction_ref=DirectionRef(
                                                        value='',
                                                        version='uic',
                                                        ref='68'
                                                    )
                                                ),
                                            ],
                                            scheduled_stop_point_ref=ScheduledStopPointRef(
                                                value='',
                                                version='any',
                                                ref='uic:007300101'
                                            )
                                        ),
                                        distributor_filter=InterchangeRuleParameterStructure(
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                            operator_ref=OperatorRef(
                                                value='',
                                                ref='uic:1180',
                                                version_ref='EXTERNAL'
                                            ),
                                            all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                LineInDirectionRef(
                                                    direction_ref=DirectionRef(
                                                        value='',
                                                        version='uic',
                                                        ref='84'
                                                    )
                                                ),
                                            ],
                                            scheduled_stop_point_ref=ScheduledStopPointRef(
                                                value='',
                                                version='any',
                                                ref='uic:007300101'
                                            )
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
