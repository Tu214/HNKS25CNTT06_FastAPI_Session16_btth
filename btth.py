# Phần 1: Xác định quan hệ và vị trí khóa ngoại
# 
# 1. Quan hệ :
#    - Fleet - Driver: 1-N 
#    - Driver - Car: N-N
#
# 2. Trả lời câu hỏi thiết kế:
#    - Khóa ngoại (ForeignKey) dùng để liên kết thực thể Driver với Fleet bắt buộc phải đặt ở
#     bảng Driver. Vì đây là mối quan hệ 1-N (một Fleet có nhiều Driver, nhưng một Driver chỉ thuộc
#     một Fleet), khóa ngoại phải nằm ở bảng phía "Nhiều" để lưu trữ id của bảng phía "Một".
#    - Quan hệ Nhiều - Nhiều giữa Driver và Car được SQLAlchemy ORM cấu hình gián tiếp qua bảng trung gian tên là Booking.

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

class Fleet(Base):
    __tablename__ = 'fleets'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    drivers = relationship("Driver", back_populates="fleet")


class Driver(Base):
    __tablename__ = 'drivers'

    id = Column(Integer, primary_key=True)
    full_name = Column(String(100), nullable=False)
    status = Column(String(20))
    fleet_id = Column(Integer, ForeignKey('fleets.id'))

    fleet = relationship("Fleet", back_populates="drivers")
    
    cars = relationship("Car", secondary="bookings", back_populates="drivers")


class Car(Base):
    __tablename__ = 'cars'

    id = Column(Integer, primary_key=True)
    license_plate = Column(String(20), nullable=False)
    status = Column(String(20))

    drivers = relationship("Driver", secondary="bookings", back_populates="cars")


class Booking(Base):
    __tablename__ = 'bookings'

    id = Column(Integer, primary_key=True)
    driver_id = Column(Integer, ForeignKey('drivers.id'), nullable=False)
    car_id = Column(Integer, ForeignKey('cars.id'), nullable=False)