from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    username = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    full_name = Column(String, primary_key=False )
    is_admin = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Inquiries(Base):
    __tablename__ = 'inquiries'
    id = Column(Integer, primary_key=True, autoincrement=True )
    client_name = Column(String, primary_key=False )
    client_email = Column(String, primary_key=False )
    client_phone = Column(String, primary_key=False )
    subject = Column(String, primary_key=False )
    message = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_read = Column(Integer, primary_key=False )
    received_at = Column(String, primary_key=False )
    resolved_by_user_id = Column(Integer, primary_key=False )


class Projects(Base):
    __tablename__ = 'projects'
    id = Column(Integer, primary_key=True, autoincrement=True )
    created_by_user_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    slug = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    technologies_used = Column(String, primary_key=False )
    project_url = Column(String, primary_key=False )
    github_url = Column(String, primary_key=False )
    cover_image_url = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_featured = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Posts(Base):
    __tablename__ = 'posts'
    id = Column(Integer, primary_key=True, autoincrement=True )
    author_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    slug = Column(String, primary_key=False )
    content = Column(String, primary_key=False )
    excerpt = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_featured = Column(Integer, primary_key=False )
    view_count = Column(Integer, primary_key=False )
    published_at = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Categories(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    slug = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )


class PostCategories(Base):
    __tablename__ = 'post_categories'
    post_id = Column(Integer, primary_key=True )
    category_id = Column(Integer, primary_key=True )


