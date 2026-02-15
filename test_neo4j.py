from neo4j import GraphDatabase, TRUST_ALL_CERTIFICATES
import os
from dotenv import load_dotenv

load_dotenv()


from neo4j import GraphDatabase
import os
from dotenv import load_dotenv

load_dotenv()

driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"),
    auth=(os.getenv("NEO4J_USERNAME"), os.getenv("NEO4J_PASSWORD"))
)

with driver.session() as s:
    print(s.run("RETURN 'CONNECTED' AS msg").single()["msg"])

driver.close()

with driver.session() as s:
    print(s.run("RETURN 'CONNECTED' AS msg").single()["msg"])

driver.close()
