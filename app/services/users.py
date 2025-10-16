from sqlmodel import select

from app.models.user import User
from app.database.db_session import db_session
from app.core.security import password_hasher
from app.schemas.users import NewUser, UserUpdate

class UserService:

    @classmethod
    async def get_user_by_id(cls, user_id: int) -> User | None:
        async with db_session() as db:
            user = db.get(User, user_id)
            return user

    @classmethod
    async def get_user_by_username(cls, username: str) -> User | None:
        statement = select(User).where(User.username == username)
        async with db_session() as db:
            user = db.exec(statement).first()
            return user

    @classmethod
    async def create_user(cls, user_data: NewUser) -> User:
        print(f'Make user * user data -> {user_data}')
        # Check if user already exists
        statement = select(User).where((User.username == user_data.username)|
                                       (User.email == user_data.email)
                                       )
        async with db_session() as db:
            existing_user = db.exec(statement).first()

        if existing_user:
            if existing_user.username == user_data.username:
                raise ValueError('Username already exists')
            else:
                raise ValueError('Email already exists')

        user = User(
            username= user_data.username,
            hashed_password= password_hasher.hash(user_data.password),
            email= user_data.email,
            first_name= user_data.first_name,
            last_name= user_data.last_name,
            is_active= user_data.is_active,
        )
        async with db_session() as db:
            db.add(user)
            db.commit()
            db.refresh(user)
            return user

    @classmethod
    async def update_user(cls, user_id: int, user: UserUpdate) -> User | None:
        async with db_session() as db:
            db_user = db.get(User, user_id)
        if not db_user:
            raise ValueError('User does not exist')
        user_data = user.model_dump(exclude_unset=True)
        db_user.sqlmodel_update(user_data)
        async with db_session() as db:
            db.add(db_user)
            db.commit()
            db.refresh(db_user)
            return db_user
