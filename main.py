import sqlalchemy as sq
from sqlalchemy.orm import sessionmaker
from models import Publisher, Book, Shop, Stock, Sale  # ← create_tables не нужен

DSN = 'postgresql://postgres:your_password@localhost:5432/your_db_name'
engine = sq.create_engine(DSN)

Session = sessionmaker(bind=engine)
session = Session()

publisher_input = input("Введите имя или id издателя: ")

try:
    publisher_id = int(publisher_input)
    publisher = session.query(Publisher).filter(Publisher.id == publisher_id).first()
except ValueError:
    publisher = session.query(Publisher).filter(Publisher.name == publisher_input).first()

if not publisher:
    print("Издатель не найден")
else:
    query = session.query(
        Book.title,
        Shop.name,
        Sale.price,
        Sale.date_sale
    ).select_from(Sale)\
     .join(Stock)\
     .join(Book)\
     .join(Publisher)\
     .join(Shop)\
     .filter(Publisher.id == publisher.id)\
     .order_by(Sale.date_sale.desc())

    for title, shop_name, price, date_sale in query:
        print(f"{title} | {shop_name} | {price} | {date_sale.strftime('%d-%m-%Y')}")

session.close()
