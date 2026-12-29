from ooxml.models.ct_number import CtNumber
from ooxml.models.ct_record import CtRecord
from ooxml.models.pivot_cache_records import PivotCacheRecords


obj = PivotCacheRecords(
    r=[
        CtRecord(
            choice=[
                CtNumber(
                    v=777.0
                ),
                CtNumber(
                    v=7.0
                ),
            ]
        ),
        CtRecord(
            choice=[
                CtNumber(
                    v=7.0
                ),
                CtNumber(
                    v=7.0
                ),
            ]
        ),
        CtRecord(
            choice=[
                CtNumber(
                    v=7.0
                ),
                CtNumber(
                    v=756.0
                ),
            ]
        ),
    ],
    count=3
)
