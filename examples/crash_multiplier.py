"""Crash multiplier from a 52-bit slice of a hash, plus a demo hash chain.

A generic layout used by many crash games: take 52 bits of the round hash
as r and set the multiplier to max(1, floor(99 / (1 - r/2^52)) / 100).
A casino's own layout can differ, including the HMAC key, the byte encoding,
and the constant 99. This is not a betting system.
"""

import hashlib
import hmac
import math

TWO_52 = 2**52
NUMERATOR = 99


def crash_multiplier(r: int) -> float:
    if r < 0 or r >= TWO_52:
        raise ValueError("r must be an integer in 0 .. 2^52-1")
    raw = NUMERATOR / (1 - (r / TWO_52))
    return max(1.0, math.floor(raw) / 100)


def reach_count(hundredths: int) -> int:
    """How many r give floor(99/(1-r/2^52)) >= hundredths, in real arithmetic.

    Results under 100 are raised to 100, so every r reaches 1.00x.
    """
    if hundredths <= 100:
        return TWO_52
    threshold = (TWO_52 * (hundredths - NUMERATOR) + hundredths - 1) // hundredths
    return TWO_52 - threshold


def payout_count(cashout_hundredths: int, *, strict: bool) -> int:
    """Hashes that pay a cash-out of cashout_hundredths/100.

    strict=False pays when the crash point is greater than or equal to the
    cash-out. strict=True pays only when the crash point is strictly greater.
    """
    if cashout_hundredths < 101:
        raise ValueError("cash-out must be at least 1.01x")
    target = cashout_hundredths + 1 if strict else cashout_hundredths
    return reach_count(target)


def format_ratio(numerator: int, denominator: int, places: int = 6) -> str:
    scale = 10**places
    rounded = (numerator * scale + denominator // 2) // denominator
    whole, fraction = divmod(rounded, scale)
    return f"{whole}.{fraction:0{places}d}"


def demo_chain(secret: bytes, steps: int) -> list[bytes]:
    """secret, then SHA-256 of the raw bytes, repeated.

    The last element is the terminating hash. SHA-256(chain[i]) == chain[i+1].
    """
    if steps < 1:
        raise ValueError("steps must be positive")
    chain = [secret]
    for _ in range(steps):
        chain.append(hashlib.sha256(chain[-1]).digest())
    return chain


def main() -> None:
    secret = b"demo-crash-secret-not-a-wager"
    chain = demo_chain(secret, 3)
    print(f"secret {secret.decode()}")
    for index in range(1, len(chain)):
        print(f"hash_{index} {chain[index].hex()}")
        linked = hashlib.sha256(chain[index - 1]).digest() == chain[index]
        print(f"link_{index} {str(linked).lower()}")

    digest = hmac.new(b"demo-salt-not-a-round", chain[1], hashlib.sha256).hexdigest()
    hmac_r = int(digest[:13], 16)
    hmac_multiplier = crash_multiplier(hmac_r)
    print(f"hmac {digest}")
    print(f"hmac_r {hmac_r}")
    print(f"hmac_multiplier {hmac_multiplier:.2f}")

    largest_gap_numer = 0
    for hundredths in range(101, 100001):
        count = payout_count(hundredths, strict=False)
        # (hundredths/100) * count / 2^52 <= 0.99  iff  hundredths * count <= 99 * 2^52
        if hundredths * count > NUMERATOR * TWO_52:
            raise SystemExit(f"return above 0.99 at {hundredths}")
        gap_numer = NUMERATOR * TWO_52 - hundredths * count
        if gap_numer > largest_gap_numer:
            largest_gap_numer = gap_numer
        strict_count = payout_count(hundredths, strict=True)
        # return >= 1 iff hundredths * strict_count >= 100 * 2^52
        if hundredths * strict_count >= 100 * TWO_52:
            raise SystemExit(f"strict return is not below 1 at {hundredths}")
    # gap = gap_numer / (100 * 2^52); the compared product was hundredths * count
    print(
        "max_gap_below_0.99 "
        + format_ratio(largest_gap_numer, 100 * TWO_52, places=16)
    )

    for hundredths in (101, 200, 1000):
        count = reach_count(hundredths)
        at_least = payout_count(hundredths, strict=False)
        above = payout_count(hundredths, strict=True)
        print(
            f"cashout {hundredths / 100:.2f} "
            f"reach {format_ratio(count, TWO_52)} "
            f"return_at_least {format_ratio(hundredths * at_least, 100 * TWO_52)} "
            f"return_strictly_above {format_ratio(hundredths * above, 100 * TWO_52)}"
        )


if __name__ == "__main__":
    main()
