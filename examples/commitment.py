"""Generic commit-and-HMAC demo. Not an operator's formula."""

import hashlib
import hmac

SERVER_SEED = "demo-server-seed-not-a-real-bet"
CLIENT_SEED = "demo-client-seed"
NONCE = 0


def main() -> None:
    commitment = hashlib.sha256(SERVER_SEED.encode()).hexdigest()
    message = f"{CLIENT_SEED}:{NONCE}".encode()
    digest = hmac.new(SERVER_SEED.encode(), message, hashlib.sha256).hexdigest()
    print(f"commitment {commitment}")
    print(f"digest {digest}")


if __name__ == "__main__":
    main()
