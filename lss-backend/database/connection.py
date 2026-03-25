from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# 👉 ZUERST definieren
DATABASE_URL = "postgresql://edgarpoepperl@localhost/eposs360"

# 👉 DANN debuggen
print(">>> CONNECTION FILE GELADEN <<<")
print(">>> DB URL:", DATABASE_URL)

# 👉 DANN engine bauen
engine = create_engine(
    DATABASE_URL,
    echo=False
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)