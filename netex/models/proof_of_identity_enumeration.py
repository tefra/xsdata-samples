from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ProofOfIdentityEnumeration(StrEnum):
    NONE_REQUIRED = "noneRequired"
    CREDIT_CARD = "creditCard"
    PASSPORT = "passport"
    DRIVING_LICENCE = "drivingLicence"
    BIRTH_CERTIFICATE = "birthCertificate"
    MEMBERSHIP_CARD = "membershipCard"
    IDENTITY_DOCUMENT = "identityDocument"
    MEDICAL_DOCUMENT = "medicalDocument"
    STUDENT_CARD = "studentCard"
    LETTER_WITH_ADDRESS = "letterWIthAddress"
    LETTER_WITH_ADDRESS_1 = "letterWithAddress"
    MOBILE_DEVICE = "mobileDevice"
    EMAIL_ACCOUNT = "emailAccount"
    MEASUREMENT = "measurement"
    OTHER = "other"
