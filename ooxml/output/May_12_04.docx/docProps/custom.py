from ooxml.models.ct_property import CtProperty
from ooxml.models.i4 import I4
from ooxml.models.lpwstr import Lpwstr
from ooxml.models.properties_1 import Properties1


obj = Properties1(
    property=[
        CtProperty(
            choice=I4(
                value=-1862628117
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=2,
            name='_AdHocReviewCycleID'
        ),
        CtProperty(
            choice=Lpwstr(
                value='5-12-04 Announcements.doc'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=3,
            name='_EmailSubject'
        ),
        CtProperty(
            choice=Lpwstr(
                value='BESIASWR@naswdc.org'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=4,
            name='_AuthorEmail'
        ),
        CtProperty(
            choice=Lpwstr(
                value='Solt, Barbara'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=5,
            name='_AuthorEmailDisplayName'
        ),
        CtProperty(
            choice=I4(
                value=-411833245
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=6,
            name='_PreviousAdHocReviewCycleID'
        ),
        CtProperty(
            choice=Lpwstr(
                value=''
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=7,
            name='_ReviewingToolsShownOnce'
        ),
    ]
)
