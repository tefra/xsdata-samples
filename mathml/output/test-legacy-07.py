from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mn
from mathml.models.org.w3.pkg_1998.math.math_ml import TokenAttMathsize


obj = Math(
    choice=[
        Mn(
            mathsize=TokenAttMathsize.BIG,
            content=[
                '1',
            ]
        ),
    ]
)
