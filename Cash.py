import math
from decimal import Decimal, ROUND_HALF_UP

class Cash:
    def __init__(self, value=0):
        if isinstance(value, Cash):
            self._d = value._d
        else:
            # Convert to string first to avoid float precision artifacts
            self._d = Decimal(str(value)) if isinstance(value, float) else Decimal(value)

    def get_dec(self):
        return self._d
    # --- Display Methods ---
    def to_int(self):
        """Returns the integer value (truncated)."""
        return int(self._d)

    def to_currency_string(self):
        """Returns string formatted as $0.00"""
        quantized = self._d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        return f"${quantized:,.2f}"

    def to_currency_string_int(self):
        """Returns string formatted as $0.00"""
        return f"${int(self._d)}"

    def __repr__(self):
        return f"Cash({self._d})"
    
    def __str__(self):
        return self.to_currency_string()

    # --- Type Conversion for Math ---
    def __float__(self):
        return float(self._d)
    
    def __int__(self):
        return int(self._d)

    # --- Arithmetic Operators ---
    def _convert(self, other):
        return other._d if isinstance(other, Cash) else Decimal(str(other) if isinstance(other, float) else other)

    def __add__(self, other):
        return Cash(self._d + self._convert(other))
    
    def __radd__(self, other):
        return Cash(self._convert(other) + self._d)

    def __sub__(self, other):
        return Cash(self._d - self._convert(other))
    
    def __rsub__(self, other):
        return Cash(self._convert(other) - self._d)

    def __mul__(self, other):
        return Cash(self._d * self._convert(other))
    
    def __rmul__(self, other):
        return Cash(self._convert(other) * self._d)

    def __truediv__(self, other):
        return Cash(self._d / self._convert(other))
    
    def __rtruediv__(self, other):
        return Cash(self._convert(other) / self._d)
        
    def __floordiv__(self, other):
        return Cash(self._d // self._convert(other))

    # --- Comparison Operators ---
    def __eq__(self, other):
        return self._d == self._convert(other)
    
    def __lt__(self, other):
        return self._d < self._convert(other)
        
    def __le__(self, other):
        return self._d <= self._convert(other)
        
    def __gt__(self, other):
        return self._d > self._convert(other)
        
    def __ge__(self, other):
        return self._d >= self._convert(other)

    def __format__(self, format_spec):
        # Delegates formatting (e.g., ".2f") to the internal Decimal object
        return format(self._d, format_spec)