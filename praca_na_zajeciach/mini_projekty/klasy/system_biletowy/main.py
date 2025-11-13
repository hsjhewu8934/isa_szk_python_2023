from datetime import datetime, timedelta
from typing import Optional, Dict, Any


class Ticket:
    """
    Klasa bazowa biletu (bez @property i bez context):
      - prywatne pola (__price, __first_validation_at)
      - publiczne metody gettujące
      - wspólne API: validate(), is_valid(), status()
    """

    def __init__(self, ticket_id: str, purchase_date: datetime, price: float):
        self._id = ticket_id
        self._purchase_date = purchase_date
        self.__price = self._validate_price(price)
        self.__first_validation_at: Optional[datetime] = None

    # --- kontrolowany dostęp ---
    def id(self) -> str:
        return self._id

    def purchase_date(self) -> datetime:
        return self._purchase_date

    def price(self) -> float:
        return self.__price

    def first_validation_at(self) -> Optional[datetime]:
        return self.__first_validation_at

    def validate(self, when: Optional[datetime] = None) -> datetime:
        if self.__first_validation_at is None:
            self.__first_validation_at = when or datetime.now()
        return self.__first_validation_at

    def status(self) -> str:
        """Status: not_validated / valid / expired"""
        now = datetime.now()
        if self.first_validation_at() is None:
            return "not_validated"
        return "valid" if self.is_valid(now) else "expired"

    # --- polimorficzny kontrakt ---
    def is_valid(self, now: Optional[datetime] = None) -> bool:
        raise NotImplementedError

    # --- narzędzia walidacyjne ---
    @staticmethod
    def _validate_price(value: float) -> float:
        if not isinstance(value, (int, float)):
            raise TypeError("Price must be numeric.")
        if value < 0:
            raise ValueError("Price cannot be negative.")
        return float(value)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Ticket":
        t = data.get("type")
        ticket_id = data["ticket_id"]
        purchase_date = datetime.fromisoformat(data["purchase_date"])
        price = data["price"]

        if t == "single":
            return SingleRideTicket(ticket_id, purchase_date, price)
        elif t == "time":
            return TimeTicket(ticket_id, purchase_date, price, minutes=int(data["minutes"]))
        elif t == "daily":
            return DailyTicket(ticket_id, purchase_date, price)
        elif t == "weekend":
            return WeekendTicket(ticket_id, purchase_date, price)
        else:
            raise ValueError(f"Unknown ticket type: {t}")

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__} id={self.id()} status={self.status()} price={self.price()}>"


# ==================================
# TYP 1: Bilet jednorazowy (kurs)
# ==================================
class SingleRideTicket(Ticket):
    """
    Ważny przez 45 minut od pierwszej walidacji
    (symuluje czas trwania jednego kursu).
    """

    __TRIP_DURATION_MINUTES = 45

    def is_valid(self, now: Optional[datetime] = None) -> bool:
        now = now or datetime.now()
        if self.first_validation_at() is None:
            return False
        fv = self.first_validation_at()
        end_of_trip = fv + timedelta(minutes=self.__TRIP_DURATION_MINUTES)
        return fv <= now <= end_of_trip


# ==================================
# TYP 2: Bilet czasowy (X minut)
# ==================================
class TimeTicket(Ticket):
    def __init__(self, ticket_id: str, purchase_date: datetime, price: float, minutes: int):
        super().__init__(ticket_id, purchase_date, price)
        self.__duration = self._validate_minutes(minutes)

    def duration(self) -> int:
        return self.__duration

    def is_valid(self, now: Optional[datetime] = None) -> bool:
        now = now or datetime.now()
        if self.first_validation_at() is None:
            return False
        fv = self.first_validation_at()
        return fv <= now <= fv + timedelta(minutes=self.__duration)

    @staticmethod
    def _validate_minutes(value: int) -> int:
        if not isinstance(value, int):
            raise TypeError("minutes must be int")
        if value <= 0:
            raise ValueError("minutes must be > 0")
        return value


# ==================================
# TYP 3: Bilet dzienny (do końca doby)
# ==================================
class DailyTicket(Ticket):
    def is_valid(self, now: Optional[datetime] = None) -> bool:
        now = now or datetime.now()
        if self.first_validation_at() is None:
            return False
        fv = self.first_validation_at()
        end_of_day = fv.replace(hour=23, minute=59, second=59, microsecond=999999)
        return fv <= now <= end_of_day


# ==================================
# DODATKOWY TYP: Weekendowy
# ==================================
class WeekendTicket(Ticket):
    def is_valid(self, now: Optional[datetime] = None) -> bool:
        now = now or datetime.now()
        if self.first_validation_at() is None:
            return False

        fv = self.first_validation_at()
        if fv.weekday() not in (5, 6):  # tylko sobota lub niedziela
            return False

        days_to_sunday = 6 - fv.weekday()
        end_of_sunday = (fv + timedelta(days=days_to_sunday)).replace(
            hour=23, minute=59, second=59, microsecond=999999
        )
        return fv <= now <= end_of_sunday


# =========================
# PRZYKŁADOWE UŻYCIE
# =========================
if __name__ == "__main__":
    now = datetime.now()
    earlier = now - timedelta(hours=1)

    tickets = [
        SingleRideTicket("S-1", now, 4.0),
        TimeTicket("T-30", now, 6.0, minutes=30),
        DailyTicket("D-1", now, 12.0),
        WeekendTicket("W-1", now, 14.0),
        Ticket.from_dict({
            "type": "time",
            "ticket_id": "T-15",
            "purchase_date": now.isoformat(),
            "price": 4.5,
            "minutes": 15
        }),
    ]

    # Walidujemy bilety
    tickets[0].validate(earlier)
    tickets[1].validate(earlier)
    tickets[2].validate(earlier)
    tickets[3].validate(earlier)
    tickets[4].validate(now - timedelta(minutes=10))

    # Polimorficzna iteracja i sprawdzanie ważności
    print("== STATUSY BILETÓW ==")
    for t in tickets:
        print(f"{t.id():>5} | {t.__class__.__name__:>16} | status={t.status():>12} | valid_now={t.is_valid(now)}")
