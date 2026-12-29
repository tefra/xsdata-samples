from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ProofOfIdentityEnumeration(StrEnum):
    """
    Allowed values for PROOF REQUIRED Type.

    Attributes:
        NONE_REQUIRED:
        CREDIT_CARD:
        PASSPORT:
        DRIVING_LICENCE:
        BIRTH_CERTIFICATE:
        MEMBERSHIP_CARD:
        IDENTITY_DOCUMENT:
        MEDICAL_DOCUMENT:
        STUDENT_CARD:
        LETTER_WITH_ADDRESS: DEPRECATED - Use the value
            letterWithAddress
        LETTER_WITH_ADDRESS_1:
        MOBILE_DEVICE:
        EMAIL_ACCOUNT:
        MEASUREMENT:
        OTHER:
    """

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
