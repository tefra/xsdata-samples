from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import Address
from ubl.models.common.ubl_common_aggregate_components_2_5 import Contact
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import EstimatedArrivalTransportEvent
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import Period
from ubl.models.common.ubl_common_aggregate_components_2_5 import RailTransport
from ubl.models.common.ubl_common_aggregate_components_2_5 import ReceiverParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import SenderParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import SourceIssuerParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import StatusLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportMeans
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportProgressStatusRequestDocumentReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportSchedule
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import ElectronicMail
from ubl.models.common.ubl_common_basic_components_2_5 import EndDate
from ubl.models.common.ubl_common_basic_components_2_5 import EndTime
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import IssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import JourneyId
from ubl.models.common.ubl_common_basic_components_2_5 import LocationTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import RegistrationNationalityId
from ubl.models.common.ubl_common_basic_components_2_5 import ReliabilityPercent
from ubl.models.common.ubl_common_basic_components_2_5 import SequenceNumeric
from ubl.models.common.ubl_common_basic_components_2_5 import StartDate
from ubl.models.common.ubl_common_basic_components_2_5 import StartTime
from ubl.models.common.ubl_common_basic_components_2_5 import StatusAvailableIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import Telephone
from ubl.models.common.ubl_common_basic_components_2_5 import TrainId
from ubl.models.common.ubl_common_basic_components_2_5 import TransportMeansTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.maindoc.ubl_transport_progress_status_2_5 import TransportProgressStatus
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = TransportProgressStatus(
    ublversion_id=UblversionId(
        value='2.1'
    ),
    id=Id(
        value='TPSR_1'
    ),
    issue_date=IssueDate(
        value=XmlDate(2011, 10, 3)
    ),
    issue_time=IssueTime(
        value=XmlTime(14, 30, 10, 0, 60)
    ),
    status_available_indicator=StatusAvailableIndicator(
        value=True
    ),
    sender_party=SenderParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='4058673821325',
                    scheme_name='GLN',
                    scheme_agency_name='GS1'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='ARRIVA'
                )
            ),
        ),
        contact=Contact(
            name=Name(
                value='SomeName'
            ),
            telephone=Telephone(
                value='+49450557888'
            ),
            electronic_mail=ElectronicMail(
                value='SomeName@arriva.de'
            )
        )
    ),
    receiver_party=ReceiverParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='4058673827641',
                    scheme_name='GLN',
                    scheme_agency_name='GS1'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='NECOSS'
                )
            ),
        ),
        contact=Contact(
            name=Name(
                value='SomeName'
            ),
            telephone=Telephone(
                value='+49450557000'
            ),
            electronic_mail=ElectronicMail(
                value='SomeName@necoss.de'
            )
        )
    ),
    source_issuer_party=SourceIssuerParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='4058673821325',
                    scheme_name='GLN',
                    scheme_agency_name='GS1'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='ARRIVA'
                )
            ),
        ),
        contact=Contact(
            name=Name(
                value='SomeName'
            ),
            telephone=Telephone(
                value='+49450557888'
            ),
            electronic_mail=ElectronicMail(
                value='SomeName@arriva.de'
            )
        )
    ),
    transport_progress_status_request_document_reference=TransportProgressStatusRequestDocumentReference(
        id=Id(
            value='TPS_1',
            scheme_name='MovementReferenceNumber'
        )
    ),
    transport_means=TransportMeans(
        journey_id=JourneyId(
            value='RHamBrem'
        ),
        registration_nationality_id=RegistrationNationalityId(
            value='DE'
        ),
        transport_means_type_code=TransportMeansTypeCode(
            value='230'
        ),
        rail_transport=RailTransport(
            train_id=TrainId(
                value='RID01235'
            )
        )
    ),
    transport_schedule=(
        TransportSchedule(
            sequence_numeric=SequenceNumeric(
                value=Decimal(1)
            ),
            reliability_percent=ReliabilityPercent(
                value=Decimal(80)
            ),
            status_location=StatusLocation(
                location_type_code=LocationTypeCode(
                    value='13'
                ),
                address=Address(
                    id=Id(
                        value='4568763527610',
                        scheme_name='GLN',
                        scheme_agency_name='GS1'
                    ),
                    street_name=(
                        StreetName(
                            value='Ludwig-Erhard-Str. 15'
                        ),
                    ),
                    city_name=(
                        CityName(
                            value='Bremen'
                        ),
                    ),
                    country=Country(
                        identification_code=IdentificationCode(
                            value='DE'
                        )
                    )
                )
            ),
            estimated_arrival_transport_event=EstimatedArrivalTransportEvent(
                period=(
                    Period(
                        start_date=StartDate(
                            value=XmlDate(2011, 10, 3)
                        ),
                        start_time=StartTime(
                            value=XmlTime(18, 30, 10, 0, 60)
                        ),
                        end_date=EndDate(
                            value=XmlDate(2011, 10, 3)
                        ),
                        end_time=EndTime(
                            value=XmlTime(18, 35, 10, 0, 60)
                        )
                    ),
                )
            )
        ),
    )
)
