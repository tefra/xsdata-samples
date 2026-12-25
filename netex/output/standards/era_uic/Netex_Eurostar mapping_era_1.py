from netex.models.arrival_structure import ArrivalStructure
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_journey import ServiceJourney
from netex.models.timetable_frame import TimetableFrame
from netex.models.uic_operating_period import UicOperatingPeriod
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2011, 3, 24, 17, 4, 40, 873000000, 60),
    participant_ref=ParticipantRef(
        value='ERA001'
    ),
    description=MultilingualString(
        content=[
            'Example for the mapping of simple timetables',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='2011-03-24T17:04:40.873+01:00',
                version='1',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='era',
                            xmlns='era',
                            xmlns_url='http://www.era.eu/codes',
                            description=MultilingualString(
                                content=[
                                    'European Rail Authority',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='era'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceCalendarFrame(
                            id='tap:ServiceCalendarFrame',
                            version='any',
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='X45',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='111110011111001111100111110011111001111100111110011111001111100111110011111000111100011110011111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X02',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 5, 6, 0, 0, 0),
                                        valid_day_bits='1001111100111110011111001111100111110011111001111100111110011111001111100011110001111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X03',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='000000100000010000001000000100000010000001000000100000010000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X04',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='111110011111001111100111110011111001111100111110011111001111100111110011111000111100011110011111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X05',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 7, 9, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X06',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 7, 2, 0, 0, 0),
                                        valid_day_bits='100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X07',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='1000000100000010000001000000100000010000001000000100000010000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000001100000110000011000001100000110000011000001100000111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X08',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='1011111101111110111111011111101111110111111011111101111110111111011111101111110011111011111101111110111111001111101111110111111011111101111110111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X09',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 13, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='100000010000001000000100000010000001000000100000010000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X10',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10111111011111101111110111111011111101111110111111011111101111110111111001111100111110111111011111101111110011111011111101111110111111011111101111110111111011111101111110111111011111101111110111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X11',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='10111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X12',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='00100000010000001000000100000010000001000000100000000000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X13',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 4, 3, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 4, 3, 0, 0, 0),
                                        valid_day_bits='1'
                                    ),
                                    UicOperatingPeriod(
                                        id='X14',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='10000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X15',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 25, 0, 0, 0),
                                        valid_day_bits='0001111000111100011110001111000111100011110001111000111100011110001111000011100001110001111000111100011110000111000111100011110001111000111100011110001111000111100011110001111000111100011110001111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X16',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='0100000010000001000000100000010000001000000100000010000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X17',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10111111011111101111110111111011111101111110111111011111101111110111111001111100111110111111011111101111110011111011111101111110111111011111101111110111111011111101111110111111011111101111110111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X18',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 7, 3, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='1000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X19',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 6, 26, 0, 0, 0),
                                        valid_day_bits='100000010000001000000100000010000001000000100000010000000000000100000010000001100000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X20',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 4, 3, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 4, 3, 0, 0, 0),
                                        valid_day_bits='1'
                                    ),
                                    UicOperatingPeriod(
                                        id='X21',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='10111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X22',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='10011111001111100111110011111001111100111110011111001111100111110011111000111100011110011111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X23',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='1100000110000011000001100000110000011000001100000110000011000001100000111000011100001100000110000011000001110000110000011000001100000110000011000001100000110000011000001100000110000011000001100000111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X24',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='1000000100000010000001000000100000010000001000000100000010000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X25',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 8, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='11110011111001111100111110011111001111100111110011111001111100111110011111000111100011110011111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X26',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 13, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011111101111110111111011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X27',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X28',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 7, 4, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='1111110111111011111101111110111111011111101111110111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X29',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 7, 2, 0, 0, 0),
                                        valid_day_bits='101111110111111011111101111110111111011111101111110111111011111101111110111111001111101111110111111011111100111110111111011111101111110111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X30',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 28, 0, 0, 0),
                                        valid_day_bits='100000010000001000000100000010000001000000100000010000001000000100000010000001100000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X31',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10111111011111101111110111111011111101111110111111011111101111110111111001111100111110111111011111101111110011111011111101111110111111011111101111110111111011111101111110111111011111101111110111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X32',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 14, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='11111001111100111110011111001111100111110011111001111100111110011111000111100011110011111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X33',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='1100000110000011000001100000110000011000001100000110000011000001100000111000011100001100000110000011000001110000110000011000001100000110000011000001100000110000011000001100000110000011000001100000111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X34',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 13, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 29, 0, 0, 0),
                                        valid_day_bits='100000010000001000000100000010000001000000100000010000001000000100000011000001100000100000010000001000000110000010000001000000100000010000001000000100000010000001000000100000010000001000000100000011'
                                    ),
                                    UicOperatingPeriod(
                                        id='X35',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X36',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X37',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 5, 9, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='11111001111100111110001111001111100111110011111001111100111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X38',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 5, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X39',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 7, 4, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X40',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 7, 1, 0, 0, 0),
                                        valid_day_bits='100111110011111001111100111110011111001111100111110011111001111100111110001111000111100111110011111001111100011110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X41',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='10000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001000000100000010000001'
                                    ),
                                    UicOperatingPeriod(
                                        id='X42',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 27, 0, 0, 0),
                                        valid_day_bits='110111111011111101111110111111011111101111110111111011111101111110111111001111100111110111111011111101111110011111011111100111110111111011111101111110111111011111101111110111111011111101111110111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X43',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 7, 4, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 8, 26, 0, 0, 0),
                                        valid_day_bits='111110011111001111100111110011111001111100111110011111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X44',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2011, 7, 1, 0, 0, 0),
                                        valid_day_bits='100111110011111001111100111110011111001111100111110011111001111100111110001111000111100111110011111001111100011110011111000111100111110011111'
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='2011-02-07T00:00:00',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='00199121',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='sj00199121',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(10, 32, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X45'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199121-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199121-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199121-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 56, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199115',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='X01',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 5, 6, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(9, 26, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X02'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199115-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199115-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 26, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199129',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199129',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(12, 53, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X03'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199129-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199129-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 53, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199129-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 28, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199129-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 15, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='00199129-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199129b',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199129b',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 7, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(13, 2, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X04'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199129b-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199129b-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199129b-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 15, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='00199129b-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199181',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199181',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 7, 9, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(12, 2, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X05'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199181-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199181-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199181-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 16, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='00199181-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 39, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199181b',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199181b',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 7, 2, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(12, 2, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X06'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199181b-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199181b-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199181b-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 26, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199163',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199163',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(21, 2, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X07'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199163-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199163-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199163-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 15, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='00199163-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199161',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199161',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(20, 32, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X08'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199161-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199161-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199161-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 45, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='00199161-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199158',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199158',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 13, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(21, 29, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X09'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199158-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199158-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199158-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(22, 1, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199158-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(22, 39, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199158b',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199158b',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(21, 54, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X10'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199158b-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199158b-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 54, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199158b-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(22, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199157',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199157',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(19, 23, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X11'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199157-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199157-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 23, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199157-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199157-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 45, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='00199157-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199154',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199154',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(18, 53, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X12'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199154-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199154-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 53, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199154-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 51, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199154-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 30, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199154b',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199154b',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 4, 3, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 4, 3, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(20, 51, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X13'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199154b-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199154b-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 51, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199154b-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 30, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199154c',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199154c',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(20, 29, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X14'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199154c-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199154c-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199154c-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199154d',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199154d',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 25, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(20, 29, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X15'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199154d-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199154d-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199154d-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199154d-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 37, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199153',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199153',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(18, 32, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X16'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199153-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199153-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199153-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 45, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='00199153-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199153b',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199153b',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(18, 32, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X17'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199153b-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199153b-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199153b-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 33, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='00199153b-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199149',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199149',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 7, 3, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(17, 25, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X18'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199149-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199149-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 25, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199149-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 58, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199149-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 33, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='00199149-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 6, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199149b',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199149b',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 6, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(17, 25, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X19'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199149b-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199149b-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 25, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199149b-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 58, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199149b-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 33, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='00199149b-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 5, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199149c',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199149c',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 4, 3, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 4, 3, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(17, 25, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X20'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199149c-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199149c-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 25, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199149c-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 58, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199149c-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 5, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199148',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199148',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(19, 24, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X21'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199148-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199148-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 24, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199148-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199145',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199145',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(16, 32, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X22'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199145-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199145-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199145-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 45, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='00199145-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199144',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199144',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(17, 59, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X23'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199144-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199144-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199144-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 30, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199144-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 11, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199141',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199141',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(15, 32, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X24'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199141-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199141-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 32, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199141-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 56, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199139',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199139',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 8, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(15, 2, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X25'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199139-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199139-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199139-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 26, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199138',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199138',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 13, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(16, 54, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X26'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199138-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199138-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 54, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199138-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(17, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199137',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199137',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(14, 25, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X27'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199137-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199137-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(14, 25, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199137-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(14, 58, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199137-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(14, 45, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='00199137-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199132',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199132',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 7, 4, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(13, 12, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X28'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199132-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199132-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 12, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199132-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 24, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199132-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 5, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199132b',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199132b',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 7, 2, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(13, 12, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X29'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199132b-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199132b-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 12, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199132b-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 24, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199132b-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 5, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199130',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199130',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 6, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 28, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(12, 11, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X30'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199130-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199130-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 11, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199130-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(14, 24, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199130-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 5, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199126',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199126',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(11, 11, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X31'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199126-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199126-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 11, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199126-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199126-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 31, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199126-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(14, 12, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199120',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199120',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 14, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(8, 41, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X32'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199120-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199120-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 41, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199120-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 54, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199120-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 33, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199119',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199119',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(10, 2, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X33'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199119-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199119-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 2, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199119-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 26, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199116',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199116',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 13, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 29, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(9, 11, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X34'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199116-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199116-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 11, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199116-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199116-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 30, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199116-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 8, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199116b',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199116b',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(9, 11, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X35'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199116b-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199116b-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 11, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199116b-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 24, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199116b-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 3, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199114',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199114',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(8, 25, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X36'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199114-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199114-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 25, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199114-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 30, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199114-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 8, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199113',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199113',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 5, 9, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(8, 59, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X37'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199113-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199113-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199113b',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199113b',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 5, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(8, 58, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X38'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199113b-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199113b-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 58, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199113b-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 56, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199112',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199112',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 7, 4, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(9, 54, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X39'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199112-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199112-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 54, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199112-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 27, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199112b',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199112b',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 7, 1, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(10, 27, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X40'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199112b-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199112b-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 27, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199110',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199110',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 12, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(7, 12, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X41'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199110-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199110-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 12, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199110-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 59, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199110-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199110-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 8, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199109',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199109',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 27, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(7, 24, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X42'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199109-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199109-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 24, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199109-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 58, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199109-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 56, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199108',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199108',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 7, 4, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 8, 26, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(6, 33, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X43'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199108-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199108-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(6, 33, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199108-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(6, 55, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199108-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199108-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 7, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199108-6',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 42, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='00199108b',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='00199108b',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 2, 11, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 7, 1, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EUROSTAR',
                                            ]
                                        ),
                                        departure_time=XmlTime(6, 33, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X44'
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='00199108b-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015400'
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199108b-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007015440'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(6, 33, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199108b-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='007054660'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(6, 55, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='00199108b-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008728107'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199108b-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008722326'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 7, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                                Call(
                                                    id='00199108b-6',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='008814002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 42, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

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
