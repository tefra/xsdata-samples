from decimal import Decimal
from netex.models.all_modes_enumeration import AllModesEnumeration
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.codespace import Codespace
from netex.models.codespace_ref import CodespaceRef
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.connection import Connection
from netex.models.connection_end_structure import ConnectionEndStructure
from netex.models.connection_ref_structure import ConnectionRefStructure
from netex.models.country_ref import CountryRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_source import DataSource
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.interchange_rule import InterchangeRule
from netex.models.interchange_rule_parameter_structure import InterchangeRuleParameterStructure
from netex.models.interchange_rules_in_frame_rel_structure import InterchangeRulesInFrameRelStructure
from netex.models.line_in_direction_ref import LineInDirectionRef
from netex.models.line_ref import LineRef
from netex.models.locale import Locale
from netex.models.location_structure_2 import LocationStructure2
from netex.models.multilingual_string import MultilingualString
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.postal_address import PostalAddress
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_connection import SiteConnection
from netex.models.site_connection_end_structure import SiteConnectionEndStructure
from netex.models.site_frame import SiteFrame
from netex.models.stop_place import StopPlace
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.tariff_zone import TariffZone
from netex.models.tariff_zone_ref import TariffZoneRef
from netex.models.tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from netex.models.tariff_zones_in_frame_rel_structure import TariffZonesInFrameRelStructure
from netex.models.timetable_frame import TimetableFrame
from netex.models.transfer_duration_structure import TransferDurationStructure
from netex.models.transfers_in_frame_rel_structure import TransfersInFrameRelStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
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
                id='TSDUPD-example_PIEDIMULERA',
                version='1',
                description=MultilingualString(
                    content=[
                        'Draft example to map a TSDUPD location  PIEDIMULERA   into NeTEx.',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='op4_cs',
                            xmlns='op4_cs',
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
                        ref='op4_cs'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        SiteFrame(
                            id='TSDUPD-example_PIEDIMULERA',
                            version='1',
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='uic:008300003',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 10, 7, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'PIEDIMULERA',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'PIEDIMULERA ',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('46.0128'),
                                                latitude=Decimal('8.1540')
                                            )
                                        ),
                                        postal_address=PostalAddress(
                                            id='uic:008600683',
                                            version='any',
                                            country_ref=CountryRef(
                                                value='',
                                                ref=IanaCountryTldEnumeration.IT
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
                                                    ref='008300014',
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
                            id='TSDUPD-example_PIEDIMULERA',
                            version='any',
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='uic:008300003',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2021, 8, 6, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            lang='it',
                                            content=[
                                                'PIEDIMULERA',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('46.0128'),
                                            latitude=Decimal('8.1540')
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008300014'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'PIEDIMULERA',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION,
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.IT
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='uic:008300004',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2016, 4, 29, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            lang='it',
                                            content=[
                                                'PIEVE VERGONTE',
                                            ]
                                        ),
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    version='any',
                                                    ref='uic:008300014'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'PIEVE VERGONTE',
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
                                        id='uic:008300003+uic:008300003',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Default Transfer time',
                                            ]
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT15M")
                                        ),
                                        both_ways=True,
                                        from_value=SiteConnectionEndStructure(
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='uic:008300003'
                                            )
                                        ),
                                        to=SiteConnectionEndStructure(
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='uic:008300003'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='008300003+008300004',
                                        validity_conditions_or_valid_between=[
                                            ValidBetween(
                                                from_date=XmlDateTime(2016, 4, 29, 0, 0, 0),
                                                to_date=XmlDateTime(2999, 12, 31, 23, 59, 59)
                                            ),
                                        ],
                                        data_source_ref_attribute='uic:1183',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Default internal transfers  Piedimulera',
                                            ]
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT40M")
                                        ),
                                        both_ways=True,
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='Piedimulera',
                                                version='any',
                                                ref='uic:008300003'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='Pieve Vergonte',
                                                version='any',
                                                ref='uic:008300004'
                                            )
                                        )
                                    ),
                                ]
                            ),
                            tariff_zones=TariffZonesInFrameRelStructure(
                                tariff_zone_dummy=[
                                    TariffZone(
                                        id='uic:008300014',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'PIEDIMULERA',
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='TSDUPD-example_PIEDIMULERA',
                            version='1',
                            interchange_rules=InterchangeRulesInFrameRelStructure(
                                interchange_rule=[
                                    InterchangeRule(
                                        id='008300003+008300004',
                                        version='any',
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            version='any',
                                            ref='008300003+008300004'
                                        ),
                                        planned=True,
                                        minimum_transfer_time=XmlDuration("PT34M"),
                                        maximum_transfer_time=XmlDuration("PT40M"),
                                        feeder_filter=InterchangeRuleParameterStructure(
                                            operator_ref=OperatorRef(
                                                value='',
                                                version='any',
                                                ref='uic:1187'
                                            ),
                                            all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                LineInDirectionRef(
                                                    line_ref=LineRef(
                                                        value='',
                                                        ref='101',
                                                        version_ref='EXTERNAL'
                                                    )
                                                ),
                                            ]
                                        ),
                                        distributor_filter=InterchangeRuleParameterStructure(
                                            operator_ref=OperatorRef(
                                                value='',
                                                version='any',
                                                ref='uic:1180'
                                            ),
                                            all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                LineInDirectionRef(
                                                    line_ref=LineRef(
                                                        value='',
                                                        ref='71',
                                                        version_ref='EXTERNAL'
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
            ),
        ]
    )
)
