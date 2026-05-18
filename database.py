from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, Text, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from datetime import datetime
import random
import string

engine = create_engine("sqlite:///rojavabot.db")
Base = declarative_base()
Session = sessionmaker(bind=engine)

def generate_ref_code():
    return "RJV" + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    chat_id = Column(Integer, unique=True, nullable=False)
    name = Column(String)
    phone = Column(String)
    role = Column(String, default="user")
    partner_type = Column(String, nullable=True)
    balance = Column(Float, default=0.0)
    points = Column(Integer, default=0)
    referral_code = Column(String, unique=True)
    referred_by = Column(Integer, nullable=True)
    referral_count = Column(Integer, default=0)
    is_available = Column(Boolean, default=True)
    verified = Column(Boolean, default=False)
    location = Column(String, nullable=True)
    created = Column(DateTime, default=datetime.utcnow)

class PartnerProfile(Base):
    __tablename__ = "partner_profiles"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    type = Column(String)
    name = Column(String)
    phone = Column(String)
    location = Column(String)
    photo = Column(String, nullable=True)
    verified = Column(Boolean, default=False)
    commission = Column(Float, default=10.0)
    trial_end = Column(DateTime, nullable=True)
    user = relationship("User")

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    partner_id = Column(Integer, ForeignKey("partner_profiles.id"))
    name = Column(String)
    price = Column(Float)
    category = Column(String, nullable=True)
    available = Column(Boolean, default=True)

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    partner_id = Column(Integer, ForeignKey("partner_profiles.id"), nullable=True)
    driver_id = Column(Integer, nullable=True)
    type = Column(String)
    details = Column(Text)
    status = Column(String, default="pending")
    price = Column(Float, nullable=True)
    delivery_fee = Column(Float, default=0.0)
    rating = Column(Integer, nullable=True)
    created = Column(DateTime, default=datetime.utcnow)

class Ride(Base):
    __tablename__ = "rides"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    from_loc = Column(String)
    to_loc = Column(String)
    seats = Column(Integer, default=1)
    price = Column(Float, nullable=True)
    status = Column(String, default="pending")

class Ad(Base):
    __tablename__ = "ads"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String)
    desc = Column(Text, nullable=True)
    photo = Column(String, nullable=True)
    active = Column(Boolean, default=True)
    created = Column(DateTime, default=datetime.utcnow)

class ExchangeRate(Base):
    __tablename__ = "exchange_rates"
    id = Column(Integer, primary_key=True)
    currency = Column(String, unique=True)
    buy = Column(Float)
    sell = Column(Float)

class ReferralReward(Base):
    __tablename__ = "referral_rewards"
    id = Column(Integer, primary_key=True)
    referrer_chat_id = Column(Integer)
    referee_chat_id = Column(Integer)
    points_given = Column(Integer, default=0)
    created = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(engine)

# Ensure existing users have referral codes
session = Session()
for user in session.query(User).filter(User.referral_code == None).all():
    user.referral_code = generate_ref_code()
session.commit()
session.close()
