from app.database.db_session import database_engine, create_tables


# Start up Event
async def start_application():
    '''Start the application.'''
    # Create the database tables
    create_tables()
    print(' Application startup complete!')

# Shutdown Event
async def stop_application():
    '''Stop the application.'''
    # Close the database connection
    database_engine.dispose()
    print(' Database connection closed')
    print(' Application shutdown complete!')
