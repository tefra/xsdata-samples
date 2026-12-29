from ooxml.models.ct_rst import CtRst
from ooxml.models.sst import Sst


obj = Sst(
    si=[
        CtRst(
            t='mailto:test@test.com;%20test2@test.com;%252test3@test.com;%20test3@test.com;%20test4@test.com;%20test5@test.com?subject=Unsubscribe%20Request&body=Please%20unsubscribe%20me%20from%20all%20future%20communications'
        ),
    ],
    count=1,
    unique_count=1
)
