from ubl.models.common.ubl_common_aggregate_components_2_5 import ContractingParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import EncryptionCertificateAttachment
from ubl.models.common.ubl_common_aggregate_components_2_5 import EncryptionCertificatePathChain
from ubl.models.common.ubl_common_aggregate_components_2_5 import EncryptionSymmetricAlgorithm
from ubl.models.common.ubl_common_aggregate_components_2_5 import ExternalReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import Party
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import TenderEncryptionData
from ubl.models.common.ubl_common_aggregate_components_2_5 import TenderPreparation
from ubl.models.common.ubl_common_aggregate_components_2_5 import TenderingTerms
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import MessageFormat
from ubl.models.common.ubl_common_basic_components_2_5 import Oid
from ubl.models.common.ubl_common_basic_components_2_5 import TenderEnvelopeId
from ubl.models.common.ubl_common_basic_components_2_5 import Uri
from ubl.models.maindoc.ubl_prior_information_notice_2_5 import PriorInformationNotice
from xsdata.models.datatype import XmlDate


obj = PriorInformationNotice(
    issue_date=IssueDate(
        value=XmlDate(2016, 5, 29)
    ),
    contracting_party=(
        ContractingParty(
            party=Party(
                party_identification=(
                    PartyIdentification(
                        id=Id(
                            value='Other'
                        )
                    ),
                )
            )
        ),
    ),
    tendering_terms=TenderingTerms(
        tender_preparation=(
            TenderPreparation(
                tender_envelope_id=TenderEnvelopeId(
                    value='abc'
                ),
                tender_encryption_data=(
                    TenderEncryptionData(
                        message_format=MessageFormat(
                            value='1.2.840.113549.1.9.16.0.1'
                        ),
                        encryption_certificate_attachment=EncryptionCertificateAttachment(
                            external_reference=ExternalReference(
                                uri=Uri(
                                    value='www.digst.dk/udbud/NemID.cer '
                                )
                            )
                        ),
                        encryption_certificate_path_chain=(
                            EncryptionCertificatePathChain(
                                uri=Uri(
                                    value='https://www.trust2408/certPaths/Trust2408_issuingCA12_chain.p7c'
                                )
                            ),
                        ),
                        encryption_symmetric_algorithm=(
                            EncryptionSymmetricAlgorithm(
                                oid=Oid(
                                    value='2.16.840.1.101.3.4.1.2'
                                )
                            ),
                            EncryptionSymmetricAlgorithm(
                                oid=Oid(
                                    value='2.16.840.1.101.3.4.1.42'
                                )
                            ),
                        )
                    ),
                )
            ),
        )
    )
)
