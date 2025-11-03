# services/db_service.py
from models import Customer

def get_customer_by_customer_id(customer_id):
    return Customer.query.filter_by(customer_id=customer_id).first()
