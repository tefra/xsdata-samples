from ooxml.models.calc_chain import CalcChain
from ooxml.models.ct_calc_cell import CtCalcCell


obj = CalcChain(
    c=[
        CtCalcCell(
            r='A6',
            i=1,
            l=True
        ),
    ]
)
