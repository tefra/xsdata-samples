from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import AdoptionPeriod
from ubl.models.common.ubl_common_aggregate_components_2_5 import AgreementCountry
from ubl.models.common.ubl_common_aggregate_components_2_5 import CommercialContact
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import DigitalAgreementTerms
from ubl.models.common.ubl_common_aggregate_components_2_5 import DigitalCollaboration
from ubl.models.common.ubl_common_aggregate_components_2_5 import DigitalDeliveryChannel
from ubl.models.common.ubl_common_aggregate_components_2_5 import DigitalDocumentMetadata
from ubl.models.common.ubl_common_aggregate_components_2_5 import DigitalMessageDelivery
from ubl.models.common.ubl_common_aggregate_components_2_5 import DigitalProcess
from ubl.models.common.ubl_common_aggregate_components_2_5 import GovernorParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import LegalContact
from ubl.models.common.ubl_common_aggregate_components_2_5 import ParticipantParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Party
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import ReceivingDigitalService
from ubl.models.common.ubl_common_aggregate_components_2_5 import SendingDigitalService
from ubl.models.common.ubl_common_aggregate_components_2_5 import ServiceAvailabilityPeriod
from ubl.models.common.ubl_common_aggregate_components_2_5 import ServiceLevelAgreement
from ubl.models.common.ubl_common_aggregate_components_2_5 import ServiceMaintenancePeriod
from ubl.models.common.ubl_common_aggregate_components_2_5 import SupportContact
from ubl.models.common.ubl_common_aggregate_components_2_5 import TechnicalContact
from ubl.models.common.ubl_common_basic_components_2_5 import AgreementTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import AvailabilityTimePercent
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CustomizationId
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import DocumentTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import DurationMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import ElectronicMail
from ubl.models.common.ubl_common_basic_components_2_5 import EndTime
from ubl.models.common.ubl_common_basic_components_2_5 import EndpointId
from ubl.models.common.ubl_common_basic_components_2_5 import EndpointUri
from ubl.models.common.ubl_common_basic_components_2_5 import FormatId
from ubl.models.common.ubl_common_basic_components_2_5 import FridayAvailabilityIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import MaximumDataLossDurationMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import MaximumIncidentNotificationDurationMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import MeanTimeToRecoverDurationMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import MinimumDownTimeScheduleDurationMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import MinimumResponseTimeDurationMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import MondayAvailabilityIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import NetworkId
from ubl.models.common.ubl_common_basic_components_2_5 import ParticipantId
from ubl.models.common.ubl_common_basic_components_2_5 import PreviousVersionId
from ubl.models.common.ubl_common_basic_components_2_5 import PrivatePartyIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import ProfileId
from ubl.models.common.ubl_common_basic_components_2_5 import ProtocolId
from ubl.models.common.ubl_common_basic_components_2_5 import SaturdayAvailabilityIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import SchemaUri
from ubl.models.common.ubl_common_basic_components_2_5 import ServiceTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import StartTime
from ubl.models.common.ubl_common_basic_components_2_5 import SundayAvailabilityIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import TestIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import ThursdayAvailabilityIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import TuesdayAvailabilityIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.common.ubl_common_basic_components_2_5 import VersionId
from ubl.models.common.ubl_common_basic_components_2_5 import WednesdayAvailabilityIndicator
from ubl.models.maindoc.ubl_digital_agreement_2_5 import DigitalAgreement
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = DigitalAgreement(
    ublversion_id=UblversionId(
        value='2.2'
    ),
    id=Id(
        value='A54321-2016'
    ),
    issue_date=IssueDate(
        value=XmlDate(2016, 11, 7)
    ),
    agreement_type_code=AgreementTypeCode(
        value='Multilateral'
    ),
    version_id=VersionId(
        value='1.1'
    ),
    previous_version_id=PreviousVersionId(
        value='1.0'
    ),
    governor_party=GovernorParty(
        party_name=(
            PartyName(
                name=Name(
                    value='OpenPEPPOL AISBL'
                )
            ),
        ),
        postal_address=PostalAddress(
            city_name=(
                CityName(
                    value='Brussels'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='BE'
                )
            )
        )
    ),
    participant_party=(
        ParticipantParty(
            private_party_indicator=PrivatePartyIndicator(
                value=True
            ),
            party=Party(
                endpoint_id=EndpointId(
                    value='1234567987654',
                    scheme_id='GLN',
                    scheme_agency_id='9'
                ),
                party_name=(
                    PartyName(
                        name=Name(
                            value='Vendor Inc.'
                        )
                    ),
                ),
                postal_address=PostalAddress(
                    city_name=(
                        CityName(
                            value='New York'
                        ),
                    ),
                    country=Country(
                        identification_code=IdentificationCode(
                            value='US'
                        )
                    )
                )
            ),
            legal_contact=LegalContact(
                name=Name(
                    value='John Smith'
                ),
                electronic_mail=ElectronicMail(
                    value='john.smith@vendor.net'
                )
            ),
            technical_contact=TechnicalContact(
                name=Name(
                    value='Paul McQueen'
                ),
                electronic_mail=ElectronicMail(
                    value='paul.mcqueen@vendor.net'
                )
            ),
            support_contact=SupportContact(
                name=Name(
                    value='Paul McQueen'
                ),
                electronic_mail=ElectronicMail(
                    value='paul.mcqueen@vendor.net'
                )
            ),
            commercial_contact=CommercialContact(
                name=Name(
                    value='Jennifer de Niro'
                ),
                electronic_mail=ElectronicMail(
                    value='jennifer.deniro@vendor.net'
                )
            )
        ),
        ParticipantParty(
            private_party_indicator=PrivatePartyIndicator(
                value=True
            ),
            party=Party(
                endpoint_id=EndpointId(
                    value='9994567987654',
                    scheme_id='GLN',
                    scheme_agency_id='9'
                ),
                party_name=(
                    PartyName(
                        name=Name(
                            value='Buyer GmbH'
                        )
                    ),
                ),
                postal_address=PostalAddress(
                    city_name=(
                        CityName(
                            value='Munchen'
                        ),
                    ),
                    country=Country(
                        identification_code=IdentificationCode(
                            value='DE'
                        )
                    )
                )
            ),
            legal_contact=LegalContact(
                name=Name(
                    value='Peter Gruen'
                ),
                electronic_mail=ElectronicMail(
                    value='peter.gruen@buyer.de'
                )
            ),
            technical_contact=TechnicalContact(
                name=Name(
                    value='Peter Gruen'
                ),
                electronic_mail=ElectronicMail(
                    value='peter.gruen@buyer.de'
                )
            ),
            support_contact=SupportContact(
                name=Name(
                    value='Peter Gruen'
                ),
                electronic_mail=ElectronicMail(
                    value='peter.gruen@buyer.de'
                )
            ),
            commercial_contact=CommercialContact(
                name=Name(
                    value='Peter Gruen'
                ),
                electronic_mail=ElectronicMail(
                    value='peter.gruen@buyer.de'
                )
            )
        ),
    ),
    agreement_country=(
        AgreementCountry(
            identification_code=IdentificationCode(
                value='US'
            )
        ),
        AgreementCountry(
            identification_code=IdentificationCode(
                value='DE'
            )
        ),
        AgreementCountry(
            identification_code=IdentificationCode(
                value='GB'
            )
        ),
        AgreementCountry(
            identification_code=IdentificationCode(
                value='DK'
            )
        ),
    ),
    digital_agreement_terms=DigitalAgreementTerms(
        description=(
            Description(
                value='Trading Partner Agreement Terms'
            ),
        ),
        adoption_period=AdoptionPeriod(
            duration_measure=DurationMeasure(
                value=Decimal(90),
                unit_code='DAY'
            )
        ),
        service_level_agreement=(
            ServiceLevelAgreement(
                id=Id(
                    value='1'
                ),
                service_type_code=ServiceTypeCode(
                    value='AP'
                ),
                availability_time_percent=AvailabilityTimePercent(
                    value=Decimal('98.5')
                ),
                monday_availability_indicator=MondayAvailabilityIndicator(
                    value=True
                ),
                tuesday_availability_indicator=TuesdayAvailabilityIndicator(
                    value=True
                ),
                wednesday_availability_indicator=WednesdayAvailabilityIndicator(
                    value=True
                ),
                thursday_availability_indicator=ThursdayAvailabilityIndicator(
                    value=True
                ),
                friday_availability_indicator=FridayAvailabilityIndicator(
                    value=True
                ),
                minimum_response_time_duration_measure=MinimumResponseTimeDurationMeasure(
                    value=Decimal(300),
                    unit_code='SEC'
                ),
                minimum_down_time_schedule_duration_measure=MinimumDownTimeScheduleDurationMeasure(
                    value=Decimal(3),
                    unit_code='DAY'
                ),
                maximum_incident_notification_duration_measure=MaximumIncidentNotificationDurationMeasure(
                    value=Decimal(4),
                    unit_code='HUR'
                ),
                maximum_data_loss_duration_measure=MaximumDataLossDurationMeasure(
                    value=Decimal(24),
                    unit_code='HUR'
                ),
                mean_time_to_recover_duration_measure=MeanTimeToRecoverDurationMeasure(
                    value=Decimal(3),
                    unit_code='HUR'
                ),
                service_availability_period=(
                    ServiceAvailabilityPeriod(
                        start_time=StartTime(
                            value=XmlTime(9, 0, 0, 0, 0)
                        ),
                        end_time=EndTime(
                            value=XmlTime(16, 0, 0, 0, 0)
                        )
                    ),
                ),
                service_maintenance_period=(
                    ServiceMaintenancePeriod(
                        start_time=StartTime(
                            value=XmlTime(22, 0, 0, 0, 0)
                        ),
                        end_time=EndTime(
                            value=XmlTime(6, 0, 0, 0, 0)
                        )
                    ),
                )
            ),
            ServiceLevelAgreement(
                id=Id(
                    value='2'
                ),
                service_type_code=ServiceTypeCode(
                    value='AP'
                ),
                availability_time_percent=AvailabilityTimePercent(
                    value=Decimal('94.0')
                ),
                saturday_availability_indicator=SaturdayAvailabilityIndicator(
                    value=True
                ),
                sunday_availability_indicator=SundayAvailabilityIndicator(
                    value=True
                ),
                service_availability_period=(
                    ServiceAvailabilityPeriod(
                        start_time=StartTime(
                            value=XmlTime(9, 0, 0, 0, 0)
                        ),
                        end_time=EndTime(
                            value=XmlTime(16, 0, 0, 0, 0)
                        )
                    ),
                ),
                service_maintenance_period=(
                    ServiceMaintenancePeriod(
                        start_time=StartTime(
                            value=XmlTime(22, 0, 0, 0, 0)
                        ),
                        end_time=EndTime(
                            value=XmlTime(6, 0, 0, 0, 0)
                        )
                    ),
                )
            ),
        )
    ),
    digital_process=(
        DigitalProcess(
            id=Id(
                value='urn:www.cenbii.eu:profile:bii05:ver2.0'
            ),
            profile_id=ProfileId(
                value='BII'
            ),
            digital_collaboration=(
                DigitalCollaboration(
                    id=Id(
                        value='1'
                    ),
                    sending_digital_service=SendingDigitalService(
                        id=Id(
                            value='Invoice'
                        ),
                        customization_id=CustomizationId(
                            value='urn:www.cenbii.eu:transaction:biitrns010:ver2.0:extended:urn:www.peppol.eu:bis:peppol5a:ver2.0'
                        ),
                        digital_document_metadata=(
                            DigitalDocumentMetadata(
                                format_id=FormatId(
                                    value='UBL'
                                ),
                                version_id=VersionId(
                                    value='2.2'
                                ),
                                schema_uri=SchemaUri(
                                    value='urn:oasis:names:specification:ubl:schema:xsd:Invoice-2'
                                ),
                                document_type_code=DocumentTypeCode(
                                    value='380',
                                    list_id='UN/ECE 1001',
                                    list_agency_id='6'
                                )
                            ),
                        ),
                        digital_delivery_channel=(
                            DigitalDeliveryChannel(
                                network_id=NetworkId(
                                    value='OpenPEPPOL'
                                ),
                                participant_id=ParticipantId(
                                    value='1234567987654',
                                    scheme_id='GLN',
                                    scheme_agency_id='9'
                                ),
                                test_indicator=TestIndicator(
                                    value=True
                                ),
                                digital_message_delivery=DigitalMessageDelivery(
                                    protocol_id=ProtocolId(
                                        value='AS2'
                                    ),
                                    endpoint_uri=EndpointUri(
                                        value='http://as2.buyer.biz'
                                    )
                                )
                            ),
                        )
                    ),
                    receiving_digital_service=ReceivingDigitalService(
                        id=Id(
                            value='CreditNote'
                        ),
                        customization_id=CustomizationId(
                            value='urn:www.cenbii.eu:transaction:biitrns014:ver2.0:extended:urn:www.peppol.eu:bis:peppol5a:ver2.0'
                        ),
                        digital_document_metadata=(
                            DigitalDocumentMetadata(
                                format_id=FormatId(
                                    value='UBL'
                                ),
                                version_id=VersionId(
                                    value='2.2'
                                ),
                                schema_uri=SchemaUri(
                                    value='urn:oasis:names:specification:ubl:schema:xsd:CreditNote-2'
                                ),
                                document_type_code=DocumentTypeCode(
                                    value='381',
                                    list_id='UN/ECE 1001',
                                    list_agency_id='6'
                                )
                            ),
                        ),
                        digital_delivery_channel=(
                            DigitalDeliveryChannel(
                                network_id=NetworkId(
                                    value='OpenPEPPOL'
                                ),
                                participant_id=ParticipantId(
                                    value='1234567987654',
                                    scheme_id='GLN',
                                    scheme_agency_id='9'
                                ),
                                digital_message_delivery=DigitalMessageDelivery(
                                    protocol_id=ProtocolId(
                                        value='AS2'
                                    ),
                                    endpoint_uri=EndpointUri(
                                        value='http://as2.vendor.biz'
                                    )
                                )
                            ),
                        )
                    )
                ),
            )
        ),
    )
)
