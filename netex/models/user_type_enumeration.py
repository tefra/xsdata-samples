from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class UserTypeEnumeration(StrEnum):
    """
    Allowed values for USER TYPE.
    """

    ADULT = "adult"
    CHILD = "child"
    INFANT = "infant"
    SENIOR = "senior"
    STUDENT = "student"
    YOUNG_PERSON = "youngPerson"
    SCHOOL_PUPIL = "schoolPupil"
    MILITARY = "military"
    VETERAN = "veteran"
    DISABLED = "disabled"
    DISABLED_COMPANION = "disabledCompanion"
    JOB_SEEKER = "jobSeeker"
    EMPLOYEE = "employee"
    ANIMAL = "animal"
    GUIDE_DOG = "guideDog"
    MEMBER = "member"
    RESIDENT = "resident"
    OTHER = "other"
    ANYONE = "anyone"
