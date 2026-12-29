from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Import


obj = Beans(
    choice=[
        Import(
            resource='classpath:/hibernateJpa-context.xml'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd  http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd  http://www.springframework.org/schema/jdbc https://www.springframework.org/schema/jdbc/spring-jdbc.xsd  http://www.springframework.org/schema/util https://www.springframework.org/schema/util/spring-util.xsd  http://www.springframework.org/schema/task https://www.springframework.org/schema/task/spring-task.xsd',
    }
)
