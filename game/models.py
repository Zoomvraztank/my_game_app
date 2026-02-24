from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Item:
    id:int
    title:str
    price:float
    category:str

@dataclass
class Account:
    bank:str
    acc_id:str
    holder_id:str
    balance:float=0.0
    start_date:str = field(default_factory=lambda: datetime.now().isoformat())

    def deposit(self, amount:float):
        self.balance += (amount)

    def withdraw(self, amount:float):
        self.balance -= (amount)