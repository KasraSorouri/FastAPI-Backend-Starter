from contextlib import asynccontextmanager
from sqlmodel import SQLModel, Session, create_engine, text
from sqlalchemy.exc import SQLAlchemyError
# pylint: disable=unused-import
from app.models import User
from app.core.configs import settings

# Check Database Setting
if settings.DATABASE == None:
    raise ValueError("DATABASE_URL is not set")

# Settings for Sqlite
if settings.DATABASE.startswith("sqlite"):
    connect_args = {"check_same_thread": False}
    database_engine = create_engine(settings.DATABASE, echo=True, connect_args=connect_args)

# Setting for PostgreSQL
database_engine = create_engine(settings.DATABASE, echo=True)

@asynccontextmanager
async def db_session():
    '''Get a new database session.'''
    with Session(database_engine) as session:
        try:
            yield session
        finally:
            session.close()

# Check Database Connection
def connect_to_database():
    '''Test database connection (for startup)'''
    try:
        with database_engine.connect() as connect:
            result = connect.execute(text("SELECT 1"))
            if result:
                print(' Database connection successful')
                return True
            return False
    except SQLAlchemyError as e:
        print(f' Database connection failed {e}')
        return False

def create_tables():
    '''Create all tables in the database.'''
    with database_engine.connect() as conn:
        existing_tables = [table.name for table in SQLModel.metadata.sorted_tables]
        print(f"📋 Tables to be created: {existing_tables}")

        # Create tables
        SQLModel.metadata.create_all(database_engine)

        # Verify tables were created
    with database_engine.connect() as conn:
        result = conn.execute(text('''
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public'
        '''))
        created_tables = [row[0] for row in result]
        print(f'✅ Tables in database: {created_tables}')
