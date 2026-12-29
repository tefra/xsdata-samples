from mathml.models.org.w3.pkg_1998.math.math_ml import Apply
from mathml.models.org.w3.pkg_1998.math.math_ml import Ci
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mo
from mathml.models.org.w3.pkg_1998.math.math_ml import Mtext
from mathml.models.org.w3.pkg_1998.math.math_ml import Tan


obj = Math(
    choice=[
        Mtext(
            content=[
                'mixed p and c',
            ]
        ),
        Mo(
            content=[
                '+',
            ]
        ),
        Apply(
            choice=[
                Tan(

                ),
                Ci(
                    content=[
                        'ϑ',
                    ]
                ),
            ]
        ),
    ]
)
