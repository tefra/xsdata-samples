from netex.models.booking_arrangement import BookingArrangement
from netex.models.booking_arrangements_in_frame_rel_structure import BookingArrangementsInFrameRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.general_version_frame_structure import GeneralFrame
from netex.models.general_version_frame_structure import GeneralFrameMembersRelStructure
from netex.models.info_link_structure import InfoLinkStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2023, 10, 4, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='NDOV'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            GeneralFrame(
                id='test:GeneralFrame:1',
                version='1.0',
                name=MultilingualString(
                    content=[
                        'BookingArrangement test',
                    ]
                ),
                members=GeneralFrameMembersRelStructure(
                    choice=[
                        BookingArrangement(
                            id='test:BookingArrangement:1',
                            version='1.0',
                            latest_booking_time=XmlTime(16, 0, 0, 0),
                            minimum_booking_period=XmlDuration("PT1H"),
                            booking_url=InfoLinkStructure(
                                value='assitace.org.uk/wibledon'
                            )
                        ),
                    ]
                )
            ),
            ResourceFrame(
                id='test:GeneralFrame:1',
                version='1.0',
                booking_arrangements=BookingArrangementsInFrameRelStructure(
                    booking_arrangement=[
                        BookingArrangement(
                            id='test:BookingArrangement:2',
                            version='1.0',
                            latest_booking_time=XmlTime(16, 0, 0, 0),
                            minimum_booking_period=XmlDuration("PT1H"),
                            booking_url=InfoLinkStructure(
                                value='assitace.org.uk/wibledon'
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
