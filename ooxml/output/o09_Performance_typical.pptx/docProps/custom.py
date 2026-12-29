from ooxml.models.bool_mod import Bool
from ooxml.models.ct_property import CtProperty
from ooxml.models.i4 import I4
from ooxml.models.lpwstr import Lpwstr
from ooxml.models.properties_1 import Properties1


obj = Properties1(
    property=[
        CtProperty(
            choice=I4(
                value=9
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=2,
            name='PPTVer'
        ),
        CtProperty(
            choice=Bool(
                value=True
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=3,
            name='Perf'
        ),
        CtProperty(
            choice=Bool(
                value=False
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=4,
            name='Security'
        ),
        CtProperty(
            choice=Bool(
                value=False
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=5,
            name='Intl'
        ),
        CtProperty(
            choice=Lpwstr(
                value='Windows (32-bit) 5.00'
            ),
            fmtid='{D5CDD505-2E9C-101B-9397-08002B2CF9AE}',
            pid=6,
            name='Platform'
        ),
    ]
)
