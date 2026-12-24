from ubl.models.common.ubl_common_aggregate_components_2_5 import BusinessParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import DigitalCollaboration
from ubl.models.common.ubl_common_aggregate_components_2_5 import DigitalDeliveryChannel
from ubl.models.common.ubl_common_aggregate_components_2_5 import DigitalDocumentMetadata
from ubl.models.common.ubl_common_aggregate_components_2_5 import DigitalMessageDelivery
from ubl.models.common.ubl_common_aggregate_components_2_5 import DigitalProcess
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import ReceivingDigitalService
from ubl.models.common.ubl_common_aggregate_components_2_5 import SenderParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import SendingDigitalService
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingNumber
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CustomizationId
from ubl.models.common.ubl_common_basic_components_2_5 import DocumentTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import EndpointId
from ubl.models.common.ubl_common_basic_components_2_5 import EndpointUri
from ubl.models.common.ubl_common_basic_components_2_5 import FormatId
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import NetworkId
from ubl.models.common.ubl_common_basic_components_2_5 import ParticipantId
from ubl.models.common.ubl_common_basic_components_2_5 import PreviousVersionId
from ubl.models.common.ubl_common_basic_components_2_5 import ProfileId
from ubl.models.common.ubl_common_basic_components_2_5 import ProtocolId
from ubl.models.common.ubl_common_basic_components_2_5 import SchemaUri
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import TestIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.common.ubl_common_basic_components_2_5 import VersionId
from ubl.models.maindoc.ubl_digital_capability_2_5 import DigitalCapability
from xsdata.models.datatype import XmlDate


obj = DigitalCapability(
    ublversion_id=UblversionId(
        value='2.2'
    ),
    id=Id(
        value='C12345-2016'
    ),
    issue_date=IssueDate(
        value=XmlDate(2016, 11, 7)
    ),
    version_id=VersionId(
        value='1.1'
    ),
    previous_version_id=PreviousVersionId(
        value='1.0'
    ),
    sender_party=SenderParty(
        endpoint_id=EndpointId(
            value='1234567987654',
            scheme_id='GLN',
            scheme_agency_id='9'
        ),
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='DK12345678',
                    scheme_id='DK:CVR'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='Papirøen Food ApS'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Trangravsvej'
                ),
            ),
            building_number=BuildingNumber(
                value='12'
            ),
            city_name=(
                CityName(
                    value='Copenhagen'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='DK'
                )
            )
        )
    ),
    business_party=BusinessParty(
        endpoint_id=EndpointId(
            value='9994567987654',
            scheme_id='GLN',
            scheme_agency_id='9'
        ),
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='IT01234567890',
                    scheme_id='IT:VAT'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='Slow Food Srl'
                )
            ),
        ),
        postal_address=PostalAddress(
            city_name=(
                CityName(
                    value='La Spezia'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='IT'
                )
            )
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
                                        value='http://as2.papifood.dk'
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
                                        value='http://as2.papifood.dk'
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
