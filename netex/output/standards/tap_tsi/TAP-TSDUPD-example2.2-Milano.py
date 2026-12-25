from decimal import Decimal
from netex.models.accessibility_assessment import AccessibilityAssessment
from netex.models.accessibility_limitation import AccessibilityLimitation
from netex.models.accessibility_limitations_rel_structure import AccessibilityLimitationsRelStructure
from netex.models.all_modes_enumeration import AllModesEnumeration
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.alternative_name import AlternativeName
from netex.models.alternative_names_rel_structure import AlternativeNamesRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref import CodespaceRef
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.connection import Connection
from netex.models.connection_end_structure import ConnectionEndStructure
from netex.models.country_ref import CountryRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_source import DataSource
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.entity_in_version_structure import AlternativeText
from netex.models.entity_in_version_structure import AlternativeTextsRelStructure
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.journey_interchanges_in_frame_rel_structure import JourneyInterchangesInFrameRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.limitation_status_enumeration import LimitationStatusEnumeration
from netex.models.locale import Locale
from netex.models.location_structure_2 import LocationStructure2
from netex.models.mobility_facility_enumeration import MobilityFacilityEnumeration
from netex.models.mobility_facility_list import MobilityFacilityList
from netex.models.multilingual_string import MultilingualString
from netex.models.name_type_enumeration import NameTypeEnumeration
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_stop_assignment import PassengerStopAssignment
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.service_journey_interchange import ServiceJourneyInterchange
from netex.models.service_journey_interchange_version_structure import ServiceJourneyInterchangeVersionStructure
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
from netex.models.type_of_facility_ref import TypeOfFacilityRef
from netex.models.type_of_product_category_ref import TypeOfProductCategoryRef
from netex.models.vehicle_journey import VehicleJourney
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.wheelchair_access import WheelchairAccess
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2022, 1, 17, 9, 30, 46, 0, 0),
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
            ResourceFrame(
                id='TSDUPD-example_UIC- Operators)',
                version='1',
                name=MultilingualString(
                    content=[
                        'Operators referenced in this data set.  NOte this could be dropped an external references used',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='uic_cs',
                            xmlns='uic',
                            xmlns_url='http://www.uic.org/',
                            description=MultilingualString(
                                content=[
                                    'UIC data',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='uic_cs'
                    )
                ),
                data_sources=DataSourcesInFrameRelStructure(
                    data_source=[
                        DataSource(
                            id='uic:1183',
                            version='any'
                        ),
                    ]
                ),
                organisations=OrganisationsInFrameRelStructure(
                    organisation_dummy_or_transport_organisation_dummy=[
                        Operator(
                            id='uic:0064',
                            version='any'
                        ),
                        Operator(
                            id='uic:0083',
                            version='any'
                        ),
                        Operator(
                            id='uic:0086',
                            version='any'
                        ),
                        Operator(
                            id='uic:1180',
                            version='any'
                        ),
                        Operator(
                            id='uic:1187',
                            version='any'
                        ),
                    ]
                )
            ),
            CompositeFrame(
                id='TSDUPD-example_MILANO',
                version='1',
                description=MultilingualString(
                    content=[
                        'Ezample od encoding TSDUPD Milano example data set into NeTEx.',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='op3_cs',
                            xmlns='op3',
                            xmlns_url='http://www.operator.it/',
                            description=MultilingualString(
                                content=[
                                    'Operator data',
                                ]
                            )
                        ),
                        CodespaceRef(
                            value='',
                            ref='uic_cs'
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='op3_cs'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        SiteFrame(
                            id='TSDUPD-example_MILANO',
                            version='any',
                            topographic_places=TopographicPlacesInFrameRelStructure(
                                topographic_place=[
                                    TopographicPlace(
                                        id='Milano',
                                        version='any',
                                        descriptor=TopographicPlaceDescriptorVersionedChildStructure(
                                            name=MultilingualString(
                                                lang='it',
                                                content=[
                                                    'Milano',
                                                ]
                                            )
                                        ),
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.IT
                                        )
                                    ),
                                ]
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='uic:008301700',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 8, 6, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'MILANO CENTRALE MILANO',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'MILANO CENTRALE',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('45.2911'),
                                                latitude=Decimal('9.1215')
                                            )
                                        ),
                                        accessibility_assessment=AccessibilityAssessment(
                                            id='uic:008301700',
                                            version='any',
                                            mobility_impaired_access=LimitationStatusEnumeration.TRUE,
                                            limitations=AccessibilityLimitationsRelStructure(
                                                accessibility_limitation=AccessibilityLimitation(
                                                    id='uic:008301700',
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
                                                    id='uic:008301700@de',
                                                    version='any',
                                                    lang='de',
                                                    name_type=NameTypeEnumeration.TRANSLATION,
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Mailand Hauptbahnhof',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    id='uic:008301700@es',
                                                    version='any',
                                                    lang='es',
                                                    name_type=NameTypeEnumeration.TRANSLATION,
                                                    name=MultilingualString(
                                                        lang='es',
                                                        content=[
                                                            'Milan Estacion Central',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    id='uic:008301700@fr',
                                                    version='any',
                                                    lang='fr',
                                                    name_type=NameTypeEnumeration.TRANSLATION,
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'Milan Gare Centrale',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        facilities=SiteFacilitySetsRelStructure(
                                            site_facility_set_ref_or_site_facility_set=[
                                                SiteFacilitySet(
                                                    id='uic:008301700',
                                                    version='any',
                                                    type_of_facility_ref=TypeOfFacilityRef(
                                                        value='F23  - Heavily disbaled ',
                                                        ref='F23',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    mobility_facility_list=MobilityFacilityList(
                                                        value=[
                                                            MobilityFacilityEnumeration.SUITABLE_FOR_HEAVILIY_DISABLED,
                                                            MobilityFacilityEnumeration.SUITABLE_FOR_WHEELCHAIRS,
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                            value='',
                                            version='any',
                                            ref='Milano'
                                        ),
                                        locale=Locale(
                                            time_zone_offset=Decimal(-1),
                                            time_zone='CET'
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='uic:0083'
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    ref='008300111',
                                                    version_ref='EXTERNAL'
                                                ),
                                            ]
                                        ),
                                        stop_place_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                    StopPlace(
                                        id='uic:008301699',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(1987, 12, 31, 0, 0, 0),
                                                to_date=XmlDateTime(2008, 12, 1, 23, 59, 59)
                                            ),
                                        ],
                                        changed=XmlDateTime(2022, 11, 17, 8, 7, 0, 0, 0),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'MILANO CENTRALE (TR. NORD MILANO)',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'MILANO NORD ',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('45.2911'),
                                                latitude=Decimal('9.1215')
                                            )
                                        ),
                                        locale=Locale(
                                            time_zone_offset=Decimal(-1),
                                            time_zone='CET'
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='any',
                                            ref='uic:0083'
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    ref='008300111',
                                                    version_ref='EXTERNAL'
                                                ),
                                            ]
                                        ),
                                        stop_place_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='TSDUPD-example_MILANO',
                            version='any',
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='uic:008301700',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 8, 6, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        alternative_texts=AlternativeTextsRelStructure(
                                            alternative_text=[
                                                AlternativeText(
                                                    id='uic:008301700',
                                                    version='any',
                                                    text=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Mailand Hauptbahnhof',
                                                        ]
                                                    ),
                                                    attribute_name='Name',
                                                    use_for_language='de',
                                                    order=1
                                                ),
                                                AlternativeText(
                                                    id='uic:008301700',
                                                    version='any',
                                                    text=MultilingualString(
                                                        lang='es',
                                                        content=[
                                                            'Milan Estacion Central',
                                                        ]
                                                    ),
                                                    attribute_name='Name',
                                                    use_for_language='es',
                                                    order=1
                                                ),
                                                AlternativeText(
                                                    id='uic:008301700',
                                                    version='any',
                                                    text=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'Milan Gare Centrale',
                                                        ]
                                                    ),
                                                    attribute_name='Name',
                                                    use_for_language='fr',
                                                    order=1
                                                ),
                                            ]
                                        ),
                                        version='any',
                                        name=MultilingualString(
                                            lang='it',
                                            content=[
                                                'Milano Centrale',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('45.2911'),
                                            latitude=Decimal('9.1215')
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008300111'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Milano',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.IT
                                        ),
                                        at_centre=True
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008301699',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(1987, 12, 31, 0, 0, 0),
                                                to_date=XmlDateTime(2008, 12, 1, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            lang='it',
                                            content=[
                                                'MILANO CENTRALE (TR. NORD MILANO)',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('45.2911'),
                                            latitude=Decimal('9.1215')
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008300111'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Milano',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.IT
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008301631',
                                        version='any',
                                        name=MultilingualString(
                                            lang='it',
                                            content=[
                                                'MILANO PORTA GENOVA',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008300111'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.IT
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008301645',
                                        version='any',
                                        name=MultilingualString(
                                            lang='it',
                                            content=[
                                                'MILANO P.GARIBALI',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008300111'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.IT
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008301647',
                                        version='any',
                                        name=MultilingualString(
                                            lang='it',
                                            content=[
                                                'MILANO P.GARIBALI PASSENTE',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008300111'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.IT
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008301649',
                                        version='any',
                                        name=MultilingualString(
                                            lang='it',
                                            content=[
                                                'MILANO PORTA VENEZIA',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008300111'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.IT
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008301701',
                                        version='any',
                                        name=MultilingualString(
                                            lang='it',
                                            content=[
                                                'MILANO LAMBrATE',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008300111'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.IT
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008301820',
                                        version='any',
                                        name=MultilingualString(
                                            lang='it',
                                            content=[
                                                'MILANO ROGOREDO',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008300111'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.IT
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:00839902',
                                        version='any',
                                        name=MultilingualString(
                                            lang='it',
                                            content=[
                                                'MILANO CITY',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008300111'
                                                ),
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.IT
                                        )
                                    ),
                                ]
                            ),
                            connections=TransfersInFrameRelStructure(
                                transfer=[
                                    SiteConnection(
                                        id='uic:008301700',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2016, 5, 26, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Default Transfer time',
                                            ]
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT15M")
                                        ),
                                        both_ways=True
                                    ),
                                    SiteConnection(
                                        id='uic:008301699',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2016, 5, 26, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Default Transfer time',
                                            ]
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT10M")
                                        ),
                                        both_ways=True
                                    ),
                                    Connection(
                                        id='008301700+008301631',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 11, 17, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                            ValidBetween(

                                            ),
                                        ],
                                        data_source_ref_attribute='uic:1183',
                                        version='any',
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT30M")
                                        ),
                                        both_ways=True,
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='uic:008301700'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='Milanao Porta Genova',
                                                ref='uic:008301631',
                                                version_ref='EXTERNAL'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='008301700+008301645',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 11, 17, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        data_source_ref_attribute='uic:1183',
                                        version='any',
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT15M")
                                        ),
                                        both_ways=True,
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='uic:008301700'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='MILANO P GARIBALDI',
                                                ref='uic:008301645',
                                                version_ref='EXTERNAL'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='008301700+008301647',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 11, 17, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        data_source_ref_attribute='uic:1183',
                                        version='any',
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT15M")
                                        ),
                                        both_ways=True,
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='MILANO P Venezia',
                                                version='any',
                                                ref='uic:008301700'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                ref='uic:008301647',
                                                version_ref='EXTERNAL'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='008301700+008301649',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 11, 17, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        data_source_ref_attribute='uic:1183',
                                        version='any',
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT15M")
                                        ),
                                        both_ways=True,
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='uic:008301700'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='MILANO PORTE VENXIANO',
                                                ref='uic:008301649',
                                                version_ref='EXTERNAL'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='008301700+008301701',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 11, 17, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        data_source_ref_attribute='uic:1183',
                                        version='any',
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT20M")
                                        ),
                                        both_ways=True,
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='uic:008301700'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='MILANO LAMBRATE',
                                                ref='uic:008301701',
                                                version_ref='EXTERNAL'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='008301700+008301820',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 11, 17, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        data_source_ref_attribute='uic:1183',
                                        version='any',
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT20M")
                                        ),
                                        both_ways=True,
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='uic:008301700'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='MILANO ROGOREDO',
                                                ref='uic:008301820',
                                                version_ref='EXTERNAL'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='008301700+008399002',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2013, 12, 2, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        data_source_ref_attribute='uic:1183',
                                        version='any',
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT15M")
                                        ),
                                        both_ways=True,
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='uic:008301700'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='MILANO CITY',
                                                ref='uic:008399002',
                                                version_ref='EXTERNAL'
                                            )
                                        )
                                    ),
                                    SiteConnection(
                                        id='008301700@0083+0064',
                                        data_source_ref_attribute='uic:1183',
                                        changed=XmlDateTime(2021, 11, 17, 8, 7, 0),
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Default Transfer time BETWEEN OPERATORS',
                                            ]
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT11M")
                                        ),
                                        both_ways=True,
                                        from_value=SiteConnectionEndStructure(
                                            authority_ref_or_operator_ref_or_operator_view=OperatorRef(
                                                value='',
                                                version='any',
                                                ref='uic:0083'
                                            )
                                        ),
                                        to=SiteConnectionEndStructure(
                                            authority_ref_or_operator_ref_or_operator_view=OperatorRef(
                                                value='',
                                                version='any',
                                                ref='uic:0064'
                                            )
                                        )
                                    ),
                                ]
                            ),
                            tariff_zones=TariffZonesInFrameRelStructure(
                                tariff_zone_dummy=[
                                    TariffZone(
                                        id='uic:008300111',
                                        version='any',
                                        responsibility_set_ref_attribute='0083',
                                        name=MultilingualString(
                                            content=[
                                                'Milano Centrale',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            stop_assignments=StopAssignmentsInFrameRelStructure(
                                stop_assignment_or_passenger_boarding_position_assignment_dummy=[
                                    PassengerStopAssignment(
                                        id='uic:008301700',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Milano Centrale',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Assign timetable Station to Physical station. ',
                                            ]
                                        ),
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='uic:008301700'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='uic:008301700'
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='TSDUPD-example_MILANO',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    VehicleJourney(
                                        id='X295',
                                        version='any',
                                        type_of_product_category_ref=TypeOfProductCategoryRef(
                                            value='Regional Train',
                                            ref='84',
                                            version_ref='EXTERNAL'
                                        )
                                    ),
                                ]
                            ),
                            journey_interchanges=JourneyInterchangesInFrameRelStructure(
                                service_journey_pattern_interchange_or_service_journey_interchange=[
                                    ServiceJourneyInterchange(
                                        id='008600683@1186+1186',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT4M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                ref='1186',
                                                version_ref='EXTERNAL'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='1186',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008600683@1186+X284',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT2M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                ref='1186',
                                                version_ref='EXTERNAL'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='X284',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008600683@1186+X295',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT4M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                ref='1186',
                                                version_ref='EXTERNAL'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                version='any',
                                                ref='X295'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008600683@1186+X298',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT6M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                ref='1186',
                                                version_ref='EXTERNAL'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='X298',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008600683@X284+1186',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT4M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                ref='X284',
                                                version_ref='EXTERNAL'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='1186',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008600683@X284+X284',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT2M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                ref='X284',
                                                version_ref='EXTERNAL'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='X284',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008600683@X284+X295',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT2M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                ref='X284',
                                                version_ref='EXTERNAL'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                version='any',
                                                ref='X295'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008600683@X295+1186',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT6M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='X295'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='1186',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008600683@X295+X284',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT2M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='X295'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='X284',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008600683@X295+X295',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT4M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='X295'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                version='any',
                                                ref='X295'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008600683@X295+X298',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT2M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='X295'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='X298',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008600683@X298+X284',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT2M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                ref='X298',
                                                version_ref='EXTERNAL'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='X284',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008600683@X298+X295',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT2M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                ref='X298',
                                                version_ref='EXTERNAL'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                version='any',
                                                ref='X295'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008600683@X298+X298',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT2M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                ref='X298',
                                                version_ref='EXTERNAL'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='X298',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='008301700@0083+0064',
                                        version='any',
                                        standard_transfer_time=XmlDuration("PT11M"),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                ref='0083',
                                                version_ref='EXTERNAL'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='0064',
                                                version_ref='EXTERNAL'
                                            ),
                                        ]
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
