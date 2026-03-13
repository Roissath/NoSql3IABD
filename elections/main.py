from neo4j import GraphDatabase
from dotenv import load_dotenv
import os


def main() -> None:
    load_dotenv()

    uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    user = os.getenv("NEO4J_USER", "neo4j")
    password = os.getenv("NEO4J_PASSWORD", "password")

    driver = GraphDatabase.driver(uri, auth=(user, password))
    with driver.session() as session:
        result = session.run("RETURN 'Neo4j OK ✅' AS message")
        print(result.single()["message"])
    driver.close()


if __name__ == "__main__":
    main()
