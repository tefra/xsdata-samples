from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class ComputationMethodEnum1(StrEnum):
    ARITHMETIC_AVERAGE_OF_SAMPLES_BASED_ON_AFIXED_NUMBER_OF_SAMPLES = (
        "arithmeticAverageOfSamplesBasedOnAFixedNumberOfSamples"
    )
    ARITHMETIC_AVERAGE_OF_SAMPLES_IN_ATIME_PERIOD = (
        "arithmeticAverageOfSamplesInATimePeriod"
    )
    HARMONIC_AVERAGE_OF_SAMPLES_IN_ATIME_PERIOD = (
        "harmonicAverageOfSamplesInATimePeriod"
    )
    MEDIAN_OF_SAMPLES_IN_ATIME_PERIOD = "medianOfSamplesInATimePeriod"
    MOVING_AVERAGE_OF_SAMPLES = "movingAverageOfSamples"
    EXTENDED = "_extended"
