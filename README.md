# Provably fair

Provably fair is a commit-then-reveal check: the operator publishes a hash of a secret server seed before the bet, your client seed and a nonce enter the result, and the revealed seed lets you recompute it.

A matching hash shows that those inputs were not swapped afterwards. It does not show that the game pays you, and it does not cancel the house edge. Gambling involves risk. Play responsibly.

![Provably fair](assets/banner.webp)

The full scheme, a worked HMAC-SHA256 round in Python and a browser demo of commit, bet and reveal are on the page [How provably fair works](docs/how-provably-fair-works/index.html).

## How provably fair works

Save the published SHA-256 commitment. Set your own client seed if the site allows it. Note the nonce for the bet. After the server seed is rotated and revealed, hash it yourself and rerun the operator’s formula. SHA-256 is specified in [FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final). The keyed hash used in the demo is HMAC, from [RFC 2104](https://www.rfc-editor.org/rfc/rfc2104). There is no single standard layout for every casino. If the site has not published its formula, you cannot verify its bets.

## Provably fair calculator

The [provably fair calculator](docs/provably-fair-calculator/index.html) checks a settled bet in the browser: SHA-256 of the revealed server seed, HMAC-SHA256 over a message you lay out from the client seed, nonce and cursor (default `client seed:nonce`), and the first 4 bytes as a number from 0 to 1. A self-test runs the seven RFC 4231 test vectors. A casino's own formula may differ. The demo values match `examples/commitment.py`.

## Crash game algorithm

How does a crash game work? The crash point is fixed before the round from a hash, usually one link in a SHA-256 chain whose end is published before any bets. A [crash game algorithm](docs/crash-game-algorithm/index.html) takes 52 bits of that hash as X and sets the multiplier to max(1, floor(99 / (1 − X)) / 100), so every cash-out target returns at most 0.99 per 1 staked. The page includes a demo chain, Python code and an in-browser round checker.

From this folder:

```bash
python3 examples/crash_multiplier.py
```

The script builds a three-link demo chain and checks the 0.99 bound for every cash-out from 1.01x to 1000x. It is not a betting system.

## Provably fair games

[Provably fair games](docs/provably-fair-games/index.html) such as dice, limbo, plinko, mines, keno and hi-lo usually start from the same stream of floats: HMAC-SHA256 with the server seed as the key and `clientSeed:nonce:round` as the message, four bytes per float. Each game then reads the float its own way: dice as `floor(float * 10001) / 100`, limbo as 0.99 / float, plinko as left or right per row, mines and keno as draws without repeats, hi-lo as `floor(float * 52)`. On the demo seeds the first float is 0.03757683536969125, the dice roll is 3.75 and limbo is 26.34x. The page has a table with links to each game's own guide and an in-browser checker. A matching result does not remove the house edge.

## Is a crypto casino legit?

A crypto casino is legit when its licence shows up as current on the regulator's own register under the same company and number the site gives you, and when it pays a small test withdrawal to your wallet. A footer seal, a company registration number or a provably fair badge is only a claim until you check it.

## Is provably fair legit?

[Is provably fair legit?](docs/is-provably-fair-legit/index.html): what the check proves, how it can fail and a checklist.

The page [Is a crypto casino legit? A 12-point check](docs/is-crypto-casino-legit/index.html) walks through the 12 checks, explains how to read a row on the Curaçao licence register and what to do when the status says Expired, and includes a browser checker for a licence row.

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

## Keno

Keno marks spots on a fixed pool, draws 20 numbers, and pays by how many of those spots were caught. On an 80-number board the catch count follows the hypergeometric distribution. Catching all 10 spots is 1 in 8,911,711.1765. The house edge is the paytable, not the numbers marked.

## Provably fair poker

[Provably fair poker](docs/provably-fair-poker/index.html): a seed-based deck shuffle without modulo bias and a hand checker.

[Keno: rules, real odds and house edge](docs/keno/index.html) works through the catch odds and a $1 teaching paytable: the expected return is between $0.7135 and $0.7718 per $1 depending on the spot count, so no row reaches $1. The script on the page reprints the table.

## Plinko

Plinko, in the fair model, is one left-or-right step per row. The slot is the number of right steps, so its chance is binomial. On 8 rows the center is 70 of 256 paths and one edge is 1 of 256. On 16 rows one edge is 1 of 65,536.

In most provably fair versions each pin is a fair left or right and you pick 8 to 16 rows. The page shows the binomial odds of each slot and recomputes the expected multiplier from a strip you type, because the multiplier strip, not the drop, sets the return.

[Plinko: how the game works and the math behind it](docs/plinko/index.html). The same path count in Spanish is [Plinko: cómo funciona el juego y sus matemáticas](docs/es/plinko/index.html).

## Plinko game

A [plinko game](docs/plinko-game/index.html) you run in the browser, with no stake. Rows run from 8 to 16. Low, medium, and high load multiplier strips built on the page so the path-weighted mean sits near 0.99 after rounding to 4 decimals. The session counts slots against the binomial paths. The strips are not a casino paytable.

## Plinko gambling

[Plinko gambling: house edge by rows and risk level](docs/plinko-gambling/index.html) works out the return of BGaming's Plinko paytable for 8 to 16 rows at low, normal and high risk: 98.91% to 99.16%, a house edge of 0.84% to 1.09%.

## Crypto casino

A crypto casino takes a cryptocurrency deposit and pays a withdrawal as a new blockchain transaction. The balance you bet from is an account credit, not coins still in your wallet. On a model even-money bet that wins with probability 99/200, expected profit is -1/100 per 1 staked. A matching fairness hash does not move that figure.

## Decentralized crypto casino

[Decentralized crypto casino](docs/decentralized-crypto-casino/index.html): on-chain games, randomness sources and a commit-reveal dice contract.

## Crypto wallet for gambling

[Best crypto wallet for online gambling: how to choose](docs/crypto-wallet-for-gambling/index.html): key control, networks and fees, with worked fee math and an address checker that runs in the browser.

## Selling crypto and gambling tax in Canada

[How to sell crypto in Canada](docs/how-to-sell-crypto/index.html): registers, steps and a CAD calculator. [Gambling tax in Canada](docs/gambling-tax-crypto-canada/index.html): crypto winnings and capital gains.

## Apuestas con criptomonedas

[Apuestas con criptomonedas](docs/es/apuestas-con-criptomonedas/index.html): momios, comisiones de red y una calculadora en pesos.

## Cambiar criptomonedas a pesos

[Cómo cambiar criptomonedas a dinero real en México](docs/es/cambiar-criptomonedas-a-pesos/index.html): SPEI, P2P, cajeros y calculadora.

## Crypto casino minimum deposit

[Crypto casino minimum deposit](docs/crypto-casino-minimum-deposit/index.html): what network fees take from small deposits, with a calculator.

## Gambling vs investing

[Gambling vs investing](docs/gambling-vs-investing/index.html): expected value, variance and time for a casino bet and a stock index.

[Crypto casino: how it works, risks and real math](docs/crypto-casino/index.html).

## Aviator

An [aviator game](docs/aviator-game/index.html) guide: Spribe's multiplayer crash game, its rules (including the 1.25x / 1.24x auto cash-out rule), how a server seed and the first three players' seeds are merged into a SHA-512 result, how fast the multiplier climbs, and what a 97% RTP means for a session.

## Aviator game demo

[Aviator game demo](docs/aviator-game-demo/index.html) covers Spribe's official free demo and what it leaves out, with a round statistics panel at the 97% RTP and a SHA-256 check for the revealed server seed.

## Is Aviator game real?

[Is Aviator game real or fake?](docs/is-aviator-game-real/index.html): what the round check proves, why predictor apps and signals can't work, and the chance of being ahead after a session at 97% RTP.

## Aviator game algorithm

[Aviator game algorithm](docs/aviator-game-algorithm/index.html): the SHA-512 round hash, the multiplier formula matched on 20 demo rounds and a browser checker.

## Aviator strategy

[Aviator strategy](docs/aviator-strategy/index.html): cash-out systems and martingale simulated at 97% RTP.

## Aviator game odds

[Aviator game odds](docs/aviator-game-odds/index.html): the chance to reach every multiplier from 1.01x to 10,000x, with a calculator.

[Aviator en español](docs/es/aviator/index.html) is the same plane game in Spanish.

## How to play keno

[How to play keno](docs/how-to-play-keno/index.html) walks through a keno ticket step by step: spots, bet, draws, multipliers and how to read a paytable. On a sample paytable a $1 ticket returns between $0.50 and $0.65 depending on the spot count, and a small planner shows the prizes and expected loss for your own ticket. [Free keno](docs/free-keno/index.html) is a no-money board with the odds of every catch and session statistics.

## Keno smart pick

A [keno smart pick](docs/keno-smart-pick/index.html) built from hot or overdue numbers has the same odds as a quick pick or your own fixed set. The page shows the math and a browser simulator for 70- and 80-number boards.

## Keno odds

[Keno odds](docs/keno-odds/index.html) lists every catch for 1 to 10 spots on a 20-of-80 draw as a percentage, a 1-in figure and an exact fraction, from 1 in 4 on a single spot to 1 in 8,911,711 for 10 of 10. The table is also a CC0 CSV ([keno-odds.csv](docs/keno-odds/keno-odds.csv)) with the Python script that builds it.

## Video keno odds

[Video keno odds](docs/video-keno-odds/index.html): paytables, return, variance and a paytable calculator.

## Dice odds calculator

[Dice odds calculator](docs/dice-odds-calculator/index.html): exact odds for any number of dice and any target, plus win chance, multiplier and expected return for roll-under crypto dice.

## Provably fair dice

[Provably fair dice](docs/provably-fair-dice/index.html): the roll formula from HMAC-SHA256 worked by hand, both roll ranges and a browser checker for a whole run of bets.

## Provably fair seed

[Provably fair seed](docs/provably-fair-seed/index.html): server seed, client seed, nonce and rotation, and what to check after the reveal.

## Best crypto casino

[Best crypto casino: how to choose](docs/best-crypto-casino/index.html) is a weighted checklist and scorecard instead of a ranking: three pass/fail conditions, six weighted criteria and a worked example.

## Crypto gambling license

[Crypto gambling license](docs/crypto-gambling-license/index.html): which regulators license crypto casinos, where their registers are and how to check a licence number in five minutes.

## Is crypto gambling legal?

[Is crypto gambling legal?](docs/is-crypto-gambling-legal/index.html): the law and the regulators on online casinos and crypto in Canada, the US, Great Britain, Australia, Germany and the Netherlands.

## Mines game

A mines game opens tiles on a grid and pays a multiplier if you cash out before a mine. With 3 mines on 25 tiles, the first safe tile has chance 22/25. At a 97% return the multiplier is 97/88, and cashing out later does not raise that return. Spribe's Mines card lists max win x5044291, which is 0.97 times C(25, 12).

## Mines strategy

[Mines strategy](docs/mines-strategy/index.html): click patterns, mine count and cash-out timing compared by exact math and simulation.

[Mines game: rules, probabilities and payout math](docs/mines-game/index.html).

[Mines game free](docs/mines-game-free/index.html) is a no-money demo where each hidden tile shows the chance of a mine and the multiplier if it is safe.

[Mines gambling game](docs/mines-gambling-game/index.html): check whether a multiplier matches the stated RTP and rebuild a board from its server seed, client seed and nonce.

## SHA256

SHA256 is the search name for the SHA-256 hash in [FIPS 180-4](https://doi.org/10.6028/NIST.FIPS.180-4). The function pads a message into 512-bit blocks and mixes each block for 64 rounds. The demo seed `pf-server-seed-demo` hashes to `db7c72760fd40ed6d97eb1b178f16111bebc06904d510b665b0b050d89f9ce1e`, the same digest Python hashlib prints. The page shows the padding, round 0, and a slider for the other rounds.

## SHA256 in Python and JavaScript

[Python SHA256](docs/python-sha256/index.html) and [JavaScript SHA256](docs/javascript-sha256/index.html): working examples for strings, files and seed commitments. [Is SHA256 secure?](docs/is-sha256-secure/index.html) covers the published attacks and what they mean in practice.

## SHA256 length

[SHA256 length](docs/sha256-length/index.html): 32 bytes, 64 hex characters, the input limit and database storage.

## SHA256 hash calculator

[SHA256 hash calculator](docs/sha256-hash-calculator/index.html): text, hex, Base64 or a file, with a comparison that explains mismatches.

## SHA256 command line

[SHA256 command line](docs/sha256-command-line/index.html): strings, files and folders on Linux, macOS and PowerShell.

## HMAC in Python

[HMAC in Python](docs/hmac-python/index.html): hmac and hashlib examples, compare_digest and webhook checks.

## HMAC key

[HMAC key](docs/hmac-key/index.html): length rules from RFC 2104 and NIST, a browser key generator, storage and rotation.

## HMAC vs hash

[HMAC vs hash](docs/hmac-vs-hash/index.html): what each one proves and why sha256(key+msg) can be forged.

[How the SHA256 hash function works](docs/sha256/index.html)

## Crash game

A [crash game](docs/crash-game/index.html) is a bet on a multiplier that climbs from 1.00x until it stops; you win stake times the multiplier if you cash out first. On a 99% game every target returns 0.99 per 1 staked, and cashing out by hand is just a target chosen in advance. The page replays 500 demo rounds with a curve, crash points and their spread.

## Crash game free

[Crash game free](docs/crash-game-free/index.html) is a no-money crash demo with a fresh SHA-256 hash chain per session, a panel that compares your rounds with the formula and a round checker.

## Plinko free

[Plinko free](docs/plinko-free/index.html) is a no-money demo with session statistics: drops, actual return against the expected one, the longest losing run, and how a demo differs from playing for money.

[Plinko simulator](docs/plinko-simulator/index.html) drops up to 1,000,000 balls in the browser, compares each slot with the binomial odds, runs a chi-squared test and exports the drops as CSV.

## Pages

- [How provably fair works](docs/how-provably-fair-works/index.html)
- [Provably fair calculator](docs/provably-fair-calculator/index.html)
- [Crash game](docs/crash-game/index.html)
- [Crash game algorithm](docs/crash-game-algorithm/index.html)
- [Plane crash game](docs/plane-crash-game/index.html)
- [Provably fair games](docs/provably-fair-games/index.html)
- [Provably fair hi-lo game: card odds, multipliers and verification](docs/provably-fair-hi-lo/index.html)
- [Is a crypto casino legit? A 12-point check](docs/is-crypto-casino-legit/index.html)
- [Crypto casino](docs/crypto-casino/index.html)
- [Best crypto casino: how to choose, a checklist](docs/best-crypto-casino/index.html)
- [Best crypto casino Reddit advice, fact-checked](docs/best-crypto-casino-reddit/index.html)
- [Crypto casino Canada: legal status and a safety checklist](docs/crypto-casino-canada/index.html)
- [Crypto casino Ontario: what iGaming Ontario allows](docs/crypto-casino-ontario/index.html)
- [Crypto gambling: how it differs from regular casinos](docs/crypto-gambling/index.html)
- [Crypto gambling sites: a 10-minute verification method](docs/crypto-gambling-sites/index.html)
- [Keno](docs/keno/index.html)
- [Keno odds](docs/keno-odds/index.html)
- [Dice odds calculator](docs/dice-odds-calculator/index.html)
- [Dice gambling: crypto dice rules, payout formula and house edge](docs/dice-gambling/index.html)
- [Gambling dice games: craps, sic bo, chuck-a-luck and crypto dice compared](docs/gambling-dice-games/index.html)
- [Keno smart pick](docs/keno-smart-pick/index.html)
- [How to play keno](docs/how-to-play-keno/index.html)
- [Free keno](docs/free-keno/index.html)
- [Plinko](docs/plinko/index.html)
- [Plinko free](docs/plinko-free/index.html)
- [Plinko simulator](docs/plinko-simulator/index.html)
- [Plinko in Canada: where it's legal and how the odds work](docs/plinko-canada/index.html)
- [Plinko game](docs/plinko-game/index.html)
- [Plinko en español](docs/es/plinko/index.html)
- [Aviator en español](docs/es/aviator/index.html)
- [Plinko juego online: simulador con probabilidades reales](docs/es/plinko-juego/index.html)
- [Plinko free: demo gratis sin dinero y sin registro](docs/es/plinko-gratis/index.html)
- [Coin flip online: lanza una moneda justa y verificable](docs/es/coin-flip-online/index.html)
- [Plinko casino: cómo revisar el sitio antes de jugar](docs/es/plinko-casino/index.html)
- [¿Plinko es seguro? Cómo saber si un Plinko es confiable](docs/es/plinko-es-seguro/index.html)
- [Aviator casino: qué revisar antes de apostar](docs/es/aviator-casino/index.html)
- [Casino cripto: cómo funciona y cómo verificarlo](docs/es/casino-cripto/index.html)
- [Mines casino: reglas, probabilidades y ventaja de la casa](docs/es/mines-casino/index.html)
- [Aviator game](docs/aviator-game/index.html)
- [Aviator Casino Game: How to Check a Site Before Playing](docs/aviator-casino-game/index.html)
- [Aviator Game Owner: Who Made It and Where It Is Licensed](docs/aviator-game-owner/index.html)
- [Mines game](docs/mines-game/index.html)
- [Mines game free](docs/mines-game-free/index.html)
- [Mines gambling game: is it fair and who has the edge?](docs/mines-gambling-game/index.html)
- [HMAC: hash-based message authentication code](docs/hmac/index.html)
- [HMAC SHA256: sign, verify and test vectors](docs/hmac-sha256/index.html)
- [SHA256 checksum: verify a file or a published seed list](docs/sha256-checksum/index.html)
- [SHA256 decrypt: why hashes can't be reversed](docs/sha256-decrypt/index.html)
- [SHA256 encryption? Why hashing isn't encryption](docs/sha256-encryption/index.html)
- [MD5 vs SHA256 vs SHA1 vs SHA512: which to trust](docs/md5-vs-sha256/index.html)
- [SHA256](docs/sha256/index.html)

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
