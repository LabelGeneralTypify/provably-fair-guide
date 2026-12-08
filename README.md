# Provably fair

Provably fair is a commit-then-reveal check: the operator publishes a hash of a secret server seed before the bet, your client seed and a nonce enter the result, and the revealed seed lets you recompute it.

A matching hash shows that those inputs were not swapped afterwards. It does not show that the game pays you, and it does not cancel the house edge. Gambling involves risk. Play responsibly.

![Provably fair](assets/banner.webp)

The full scheme, a worked HMAC-SHA256 round in Python and a browser demo of commit, bet and reveal are on the page How provably fair works.

## How provably fair works

Save the published SHA-256 commitment. Set your own client seed if the site allows it. Note the nonce for the bet. After the server seed is rotated and revealed, hash it yourself and rerun the operator’s formula. SHA-256 is specified in [FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final). The keyed hash used in the demo is HMAC, from [RFC 2104](https://www.rfc-editor.org/rfc/rfc2104). There is no single standard layout for every casino. If the site has not published its formula, you cannot verify its bets.

## Server seed, client seed, and nonce

| Input | Role |
|---|---|
| Server seed | Secret. Hashed and shown before the bets that use it. Revealed only when you rotate it. |
| Client seed | Your input. Change it after the commitment, or the operator may have picked both seeds. |
| Nonce | Counter. One step per bet so the same seeds do not repeat the same digest. |

## Check a commitment locally

The script below is a generic demo, not a wager. From this folder:

```bash
python3 examples/commitment.py
```

```python
import hashlib
import hmac

server_seed = "demo-server-seed-not-a-real-bet"
client_seed = "demo-client-seed"
nonce = 0

commitment = hashlib.sha256(server_seed.encode()).hexdigest()
message = f"{client_seed}:{nonce}".encode()
digest = hmac.new(server_seed.encode(), message, hashlib.sha256).hexdigest()
print("commitment", commitment)
print("digest", digest)
```

Expected output:

```text
commitment ad3b6f0fda1e98839a34ec206baacc2c671adbd4bb3f4696143b6e3f52638789
digest 2f63ac508949dc1d1711750e9cf7f03d7536461216fa291ed33ecd3c612dc409
```

## What the check does not prove

Provably fair does not prove a house edge of zero, a banner RTP figure, a licence, or that a withdrawal will be paid. If the pay table is priced for the house, the player’s expected value is negative. No staking pattern in this repository changes that.

## Plinko

Plinko, in the fair model, is one left-or-right step per row. The slot is the number of right steps, so its chance is binomial. On 8 rows the center is 70 of 256 paths and one edge is 1 of 256. On 16 rows one edge is 1 of 65,536.

In most provably fair versions each pin is a fair left or right and you pick 8 to 16 rows. The page shows the binomial odds of each slot and recomputes the expected multiplier from a strip you type, because the multiplier strip, not the drop, sets the return.

[Plinko: how the game works and the math behind it](docs/plinko/index.html). The same path count in Spanish is [Plinko: cómo funciona el juego y sus matemáticas](docs/es/plinko/index.html).

## Plinko game

A [plinko game](docs/plinko-game/index.html) you run in the browser, with no stake. Rows run from 8 to 16. Low, medium, and high load multiplier strips built on the page so the path-weighted mean sits near 0.99 after rounding to 4 decimals. The session counts slots against the binomial paths. The strips are not a casino paytable.

## Aviator

An [aviator game](docs/aviator-game/index.html) guide: Spribe's multiplayer crash game, its rules (including the 1.25x / 1.24x auto cash-out rule), how a server seed and the first three players' seeds are merged into a SHA-512 result, how fast the multiplier climbs, and what a 97% RTP means for a session.

[Aviator en español](docs/es/aviator/index.html) is the same plane game in Spanish.

## Mines game

A mines game opens tiles on a grid and pays a multiplier if you cash out before a mine. With 3 mines on 25 tiles, the first safe tile has chance 22/25. At a 97% return the multiplier is 97/88, and cashing out later does not raise that return. Spribe's Mines card lists max win x5044291, which is 0.97 times C(25, 12).

[Mines game: rules, probabilities and payout math](docs/mines-game/index.html).

## Crash game

A [crash game](docs/crash-game/index.html) is a bet on a multiplier that climbs from 1.00x until it stops; you win stake times the multiplier if you cash out first. On a 99% game every target returns 0.99 per 1 staked, and cashing out by hand is just a target chosen in advance. The page replays 500 demo rounds with a curve, crash points and their spread.

## Plinko free

[Plinko free](docs/plinko-free/index.html) is a no-money demo with session statistics: drops, actual return against the expected one, the longest losing run, and how a demo differs from playing for money.

## Pages

- [Crash game](docs/crash-game/index.html)
- [Plinko](docs/plinko/index.html)
- [Plinko free](docs/plinko-free/index.html)
- [Plinko game](docs/plinko-game/index.html)
- [Plinko en español](docs/es/plinko/index.html)
- [Aviator en español](docs/es/aviator/index.html)
- [Aviator game](docs/aviator-game/index.html)
- [Mines game](docs/mines-game/index.html)

## Questions people ask

### What is provably fair?

A published hash locks the server seed before the bet. You recompute that hash, and the result, after the seed is revealed.

### How does provably fair work?

Commitment first, then your client seed, then a nonce per bet, then reveal and compare. Use the formula the operator actually published.

### Does provably fair mean the casino has no edge?

No. It checks one round’s integrity. It does not make a betting system profitable.

### Is one provably fair checker valid for every casino?

No. The calculator on this site lets you set the message layout, but the operator's published formula decides which one is right.

Updated 8 December 2026.

Gambling involves risk. Play responsibly. Help: [Gambling Therapy](https://gamblingtherapy.org/). 18+.

This guide is not directed at residents of the United States, the United Kingdom, France, the Netherlands, Slovakia, Brazil, Germany, Japan, India, Argentina, Kazakhstan, or Australia.
