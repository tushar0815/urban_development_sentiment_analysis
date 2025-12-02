from sqlalchemy import create_engine
import os
DB_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/urban")
engine = create_engine(DB_URL)
