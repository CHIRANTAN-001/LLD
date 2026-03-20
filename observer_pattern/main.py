"""
Observer Pattern — Walmart "Notify Me" Example
================================================
Pattern: Observer (also called Publisher/Subscriber)
Use case: Customers subscribe to out-of-stock products and get
          notified automatically when stock is replenished.
"""

from abc import ABC, abstractmethod
from typing import List

# ─────────────────────────────────────────────
# INTERFACES (Contracts)
# ─────────────────────────────────────────────

class Observer(ABC):
    @abstractmethod
    def update(self, product_name: str, price: float) -> None:
        pass


class Subject(ABC):
    """
    Every product MUST implement this.
    """
    @abstractmethod
    def subscribe(self, observer: Observer) -> None:
        pass
    @abstractmethod
    def unsubscribe(self, observer: Observer) -> None:
        pass

    @abstractmethod
    def notify_all(self) -> None:
        pass

# ─────────────────────────────────────────────
# CONCRETE OBSERVERS (Notification channels)
# ─────────────────────────────────────────────

class EmailNotifier(Observer):
    def __init__(self, email: str):
        self.email = email
    
    def update(self, product_name: str, price: float) -> None:
        print(f"Email -> {self.email}: '{product_name}' is back in stock for ${price:.2f}!")
    
class SMSNotifier(Observer):
    def __init__(self, phone_number: str):
        self.phone_number = phone_number
    
    def update(self, product_name: str, price: float) -> None:
        print(f"SMS -> {self.phone_number}: '{product_name}' is back in stock for ${price:.2f}!")

class AppNotifier(Observer):
    def __init__(self, app_name: str):
        self.app_name = app_name
    
    def update(self, product_name: str, price: float) -> None:
        print(f"App -> {self.app_name}: '{product_name}' is back in stock for ${price:.2f}!")


class WishlistNotifier(Observer):
    def __init__(self, wishlist_name: str):
        self.wishlist_name = wishlist_name
    
    def update(self, product_name: str, price: float) -> None:
        print(f"Wishlist -> {self.wishlist_name}: '{product_name}' is back in stock for ${price:.2f}!")
        

# ─────────────────────────────────────────────
# CONCRETE SUBJECT (The product being watched)
# ─────────────────────────────────────────────
class Product(Subject):
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price
        self._stock = 0
        self._observers: List[Observer] = []
        
    def subscribe(self, observer: Observer) -> None:
        if observer not in self._observers:
            self._observers.append(observer)
            print(f"{observer} subscribed to {self.name}")
    
    def unsubscribe(self, observer: Observer) -> None:
        if observer in self._observers:
            self._observers.remove(observer)
            print(f"{observer} unsubscribed from {self.name}")
    
    def notify_all(self) -> None:
        print(f"\n  🚀 Notifying {len(self._observers)} subscriber(s) about '{self.name}'...")
        
        for observer in self._observers:
            observer.update(self.name, self.price)
    
    @property
    def stock(self) -> int:
        return self._stock
    
    @stock.setter
    def stock(self, quantity: int) -> None:
        was_out_of_stock = self._stock == 0
        self._stock = quantity
        
        if was_out_of_stock and quantity > 0:
            self.notify_all()
    
    def __repr__(self) -> str:
         return f"Product(name={self.name!r}, stock={self._stock}, subscribers={len(self._observers)})"
     


# ─────────────────────────────────────────────
# DEMO — Simulating the Walmart flow
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  WALMART — 'Notify Me' Feature Demo")
    print("=" * 55)
    
    # 1. Product goes out of stock
    ps5 = Product("PlayStation 5", 499.99)
    ps5.stock = 0
    print(f"\n[1] Product '{ps5.name}' is out of stock.")
    
    # 2. Customer sign up for notifications
    print("\n[2] Customers clicking 'Notify Me'...")
    alice_email  = EmailNotifier("alice@gmail.com")
    bob_sms      = SMSNotifier("+1-555-0101")
    charlie_app  = AppNotifier("user_charlie_42")
    diana_wish   = WishlistNotifier("user_diana_99")
    
    ps5.subscribe(alice_email)
    ps5.subscribe(bob_sms)
    ps5.subscribe(charlie_app)
    ps5.subscribe(diana_wish)
    
    # 3. Bob changes his mind and unsubscribes
    print("\n[3] Bob unsubscribes...")
    ps5.unsubscribe(bob_sms)
    
     # 4. Product is restocked — observers fire automatically
    print("\n[4] Walmart restocks 50 units...")
    ps5.stock = 50  # This triggers notify_all() internally
    
     # 5. Late subscriber gets no notification (already in stock)
    print("\n[5] Eve subscribes AFTER restock (gets nothing now):")
    eve_email = EmailNotifier("eve@outlook.com")
    ps5.subscribe(eve_email)
    # No notification fires because stock is already > 0
    
     # 6. Goes out of stock again, then restocked — Eve gets notified
    print("\n[6] Sells out again, then restocked...")
    ps5.stock = 0   # sells out
    ps5.stock = 30  # restocked — Alice, Charlie, Diana, and Eve all notified
 