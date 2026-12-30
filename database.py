from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# mysql+pymysql://<user>:<password>@<host>:<port>/<database>
#DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/community_library"
DATABASE_URL="postgresql+psycopg2://booktraker_db_user:OKjz7OucjIh3KmeZumypzsSdBINg6GYj@dpg-dcqgd088v5cc7395ahi0-a.oregon-postgres.render.com/booktraker_db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
