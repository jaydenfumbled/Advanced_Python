"""
Assignment 05: Configurable Payment Processing System using the Strategy Pattern

Participants:
    PaymentStrategy (abstract)  - common interface: validate() and pay()
    Concrete strategies          - CreditCardPayment, PayPalPayment, UPIPayment, NetBankingPayment
    PaymentProcessor (Context)   - delegates to the current strategy, never has if/elif per method
    Receipt                      - result of every payment
"""

import functools
import uuid
from abc import ABC, abstractmethod
from datetime import datetime


# ---------------------------------------------------------------- Receipt
class Receipt:
    def __init__(self, amount, method, status):
        self.txn_id = uuid.uuid4().hex[:10].upper()
        self.amount = amount
        self.method = method
        self.status = status
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def __str__(self):
        return (f"Receipt[{self.txn_id}] {self.method} | "
                f"Rs.{self.amount:.2f} | {self.status} | {self.timestamp}")

    def __repr__(self):
        return f"Receipt(txn_id={self.txn_id!r}, status={self.status!r})"


# ---------------------------------------------------------------- Strategy interface
class PaymentStrategy(ABC):
    name = "Generic Payment"

    @abstractmethod
    def validate(self):
        """Return True if the payment details are valid."""

    @abstractmethod
    def pay(self, amount):
        """Process the payment and return a Receipt."""

    def _make_receipt(self, amount, status):
        return Receipt(amount, self.name, status)


# ---------------------------------------------------------------- Concrete strategies
class CreditCardPayment(PaymentStrategy):
    name = "Credit Card"

    def __init__(self, card_number, cvv, expiry):
        self.card_number = card_number
        self.cvv = cvv
        self.expiry = expiry          # "MM/YY"

    def validate(self):
        digits = self.card_number.replace(" ", "")
        return (digits.isdigit() and len(digits) == 16
                and self.cvv.isdigit() and len(self.cvv) == 3
                and len(self.expiry) == 5 and self.expiry[2] == "/")

    def pay(self, amount):
        if not self.validate():
            return self._make_receipt(amount, "FAILED (invalid card details)")
        last4 = self.card_number.replace(" ", "")[-4:]
        print(f"  Charging Rs.{amount} to card ending {last4}")
        return self._make_receipt(amount, "SUCCESS")


class PayPalPayment(PaymentStrategy):
    name = "PayPal"

    def __init__(self, email, password):
        self.email = email
        self.password = password

    def validate(self):
        return "@" in self.email and "." in self.email and len(self.password) >= 6

    def pay(self, amount):
        if not self.validate():
            return self._make_receipt(amount, "FAILED (invalid PayPal login)")
        print(f"  Paying Rs.{amount} through PayPal account {self.email}")
        return self._make_receipt(amount, "SUCCESS")


class UPIPayment(PaymentStrategy):
    name = "UPI"

    def __init__(self, upi_id):
        self.upi_id = upi_id

    def validate(self):
        return "@" in self.upi_id

    def pay(self, amount):
        if not self.validate():
            return self._make_receipt(amount, "FAILED (invalid UPI ID)")
        print(f"  Sending Rs.{amount} via UPI to {self.upi_id}")
        return self._make_receipt(amount, "SUCCESS")


class NetBankingPayment(PaymentStrategy):
    name = "Net Banking"

    def __init__(self, bank_name, account_number):
        self.bank_name = bank_name
        self.account_number = account_number

    def validate(self):
        return bool(self.bank_name) and self.account_number.isdigit() and len(self.account_number) >= 9

    def pay(self, amount):
        if not self.validate():
            return self._make_receipt(amount, "FAILED (invalid bank details)")
        print(f"  Transferring Rs.{amount} from {self.bank_name} account "
              f"XXXX{self.account_number[-4:]}")
        return self._make_receipt(amount, "SUCCESS")


# ---------------------------------------------------------------- Logging decorator
def log_transaction(func):
    @functools.wraps(func)
    def wrapper(self, amount):
        method = self.strategy.name if self.strategy else "None"
        print(f"[LOG] Starting payment of Rs.{amount} using {method}")
        receipt = func(self, amount)
        print(f"[LOG] Finished payment: {receipt.status}")
        return receipt
    return wrapper


# ---------------------------------------------------------------- Context
class PaymentProcessor:
    _registry = {}                    # key -> strategy class (shared by the class)

    def __init__(self, strategy=None):
        self.strategy = strategy

    def set_strategy(self, strategy):
        print(f"[CONFIG] Switching payment method to {strategy.name}")
        self.strategy = strategy

    @log_transaction
    def process_payment(self, amount):
        if self.strategy is None:
            return Receipt(amount, "None", "FAILED (no payment method set)")
        return self.strategy.pay(amount)

    @classmethod
    def register_strategy(cls, key, strategy_cls):
        cls._registry[key] = strategy_cls
        print(f"[REGISTRY] Registered '{key}' -> {strategy_cls.__name__}")

    @classmethod
    def available_methods(cls):
        return list(cls._registry.keys())

    @classmethod
    def create(cls, key, **kwargs):
        if key not in cls._registry:
            raise ValueError(f"Unknown payment method '{key}'. "
                             f"Available: {cls.available_methods()}")
        strategy_cls = cls._registry[key]
        return cls(strategy_cls(**kwargs))


# ---------------------------------------------------------------- Driver code
if __name__ == "__main__":
    # Register all strategies by name
    PaymentProcessor.register_strategy("credit_card", CreditCardPayment)
    PaymentProcessor.register_strategy("paypal", PayPalPayment)
    PaymentProcessor.register_strategy("upi", UPIPayment)
    PaymentProcessor.register_strategy("net_banking", NetBankingPayment)
    print("Available methods:", PaymentProcessor.available_methods())

    # Build a processor just by naming a key
    print()
    processor = PaymentProcessor.create("upi", upi_id="user@okbank")
    print(processor.process_payment(1500))

    # Switch strategy at run time: Credit Card
    print()
    processor.set_strategy(CreditCardPayment("4111 1111 1111 1111", "123", "12/28"))
    print(processor.process_payment(2499.50))

    # Switch strategy at run time: Net Banking
    print()
    processor.set_strategy(NetBankingPayment("State Bank of India", "123456789012"))
    print(processor.process_payment(10000))

    # PayPal created through the registry
    print()
    paypal = PaymentProcessor.create("paypal", email="student@example.com", password="secret123")
    print(paypal.process_payment(750))

    # Intentionally invalid strategy -> FAILED receipt
    print()
    processor.set_strategy(UPIPayment("wrong-upi-id"))
    print(processor.process_payment(500))

    # No strategy set at all
    print()
    empty = PaymentProcessor()
    print(empty.process_payment(100))
