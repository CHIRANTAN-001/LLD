from abc import ABC, abstractmethod
from dataclasses import dataclass

# ── Abstract Strategy ─────────────────────────────────────────────────────────
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> bool:
        """
        Execute the payment and return True on success.
        """
        raise NotImplementedError
    
    @abstractmethod
    def get_name(self) -> str:
        """
        Get the name of the payment strategy.
        """
        raise NotImplementedError


# ── Concrete Strategies ───────────────────────────────────────────────────────
class CreditCardStrategy(PaymentStrategy):
    def __init__(
        self,
        card_number: str,
        cvv: str,
        expiry: str
    ) -> None:
        self._card_number = card_number[-4:]  # last 4 digits
        self._cvv = cvv
        self._expiry = expiry
        
    
    def pay(self, amount: float) -> bool:
        print(f"  [Credit Card] Charging ${amount:.2f} to card ending in {self._card_number}")
        # Real code would call a payment gateway here
        return True
    
    def get_name(self) -> str:
        return f"Credit Card ending in (****{self._card_number})"
    

class PaypalStrategy(PaymentStrategy):
    def __init__(self, email: str) -> None:
        self._email = email
        
    def pay(self, amount: float) -> bool:
        print(f"  [PayPal] Charging ${amount:.2f} to {self._email}")
        # Real code would call a payment gateway here
        return True

    def get_name(self) -> str:
        return f"PayPal ({self._email})"


class CryptoStrategy(PaymentStrategy):
    def __init__(self, address: str) -> None:
        self._address = address
        
    def pay(self, amount: float) -> bool:
        print(f"  [Crypto] Charging ${amount:.2f} to {self._address}")
        # Real code would call a payment gateway here
        return True

    def get_name(self) -> str:
        return f"Crypto ({self._address})"
    

# ── Context ───────────────────────────────────────────────────────────────────
@dataclass
class CartItem:
    name: str
    price: float
    qty:int = 1
    
    @property
    def subtotal(self) -> float:
        return self.price * self.qty


class ShoppingCart:
    def __init__(self) -> None:
        self._items: list[CartItem] = []
        self._strategy: PaymentStrategy | None = None
    
    def add_item(self, item: CartItem) -> "ShoppingCart":
        self._items.append(item)
        return self 
    
    def set_payment_stragey(self, strategy: PaymentStrategy) -> "ShoppingCart":
        self._strategy = strategy
        return self
    
    @property
    def total(self) -> float:
        return sum(item.subtotal for item in self._items)
    
    def checkout(self) -> bool:
        if not self._strategy:
            raise ValueError("No payment strategy set before checkout.")

        print(f"\n🛒  Order summary:")
        for item in self._items:
            print(f"    {item.name:20s} ${item.subtotal:.2f}")
        print(f"    {'TOTAL':20s} ${self.total:.2f}")
        print(f"    Paying via: {self._strategy.get_name()}")

        success = self._strategy.pay(self.total)
        print("✅  Payment successful!\n" if success else "❌  Payment failed!\n")
        return success
    

if __name__ == "__main__":
    cart = ShoppingCart()
    
    cart.add_item(CartItem("Shoes", 49.99))
    cart.add_item(CartItem("T-Shirt", 19.99))
    
    # ── Scenario 1: pay by credit card ───────────────────────────────────────
    cart.set_payment_stragey(CreditCardStrategy("1234-5678-9012-3456", "123", "12/24"))
    cart.checkout()
    
    # ── Scenario 2: pay by PayPal ────────────────────────────────────────────
    cart.set_payment_stragey(PaypalStrategy("YV8bD@example.com"))
    cart.checkout()
    
    # ── Scenario 3: pay by Crypto ────────────────────────────────────────────
    cart.set_payment_stragey(CryptoStrategy("0x1234567890123456789012345678901234567890"))
    cart.checkout()

