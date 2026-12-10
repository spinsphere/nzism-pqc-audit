# Visual explainers: lattices and a cryptography timeline

Self-contained SVG files and the script that draws them. No JavaScript and no dependencies; they work in an
ordinary `<img>` tag. The animations loop, and show a still frame to readers who ask their system to reduce motion.

```
python3 generate.py
```

These are teaching pictures in two dimensions. Real ML-KEM and ML-DSA work with polynomials of 256 coefficients,
several at a time, and have details (compression, hints, extra rejection checks) that are left out here.

## `lattice-1-closest-point.svg`: the puzzle underneath

A lattice is every point reachable by whole-number steps along a set of basis vectors. The same lattice has many
bases. Here (3,2) and (4,3) combinations of the short pair give a long, skewed pair that generates exactly the same
points (the change of basis has determinant 1). Rounding a target onto the lattice with the short pair finds the
closest point; the same rounding with the skewed pair lands well away from it. In hundreds of dimensions, with only a
poor basis, no efficient practical method is known for finding the nearby point.

## `lattice-2-ml-kem.svg`: ML-KEM (FIPS 203)

ML-KEM rests on Module Learning With Errors: given `A` and `t = A·s + e`, with `s` and `e` small, recover `s`.
Arithmetic is modulo 3329, drawn as a dial. Each message bit is encoded as 0 or about half the modulus, then hidden
under a term built from the public key plus small noise. The holder of `s` removes the large term, leaving the encoded
bit plus a small error, and reads whichever mark is nearer. The scheme carries 256 such bits, from which both sides
derive a shared key.

## `lattice-3-ml-dsa.svg`: ML-DSA (FIPS 204)

A signature contains `z = y + c·s`: a random mask `y`, plus the challenge `c` times the secret `s`. Published without
a check, the distribution of `z` would lean towards the secret. The signer therefore rejects any `z` outside a bound
and starts again, so that accepted values have the same distribution whatever the secret is.

## `lattice-4-structure.svg`: why the keys are small

Both standards work in the ring of polynomials modulo `x^256 + 1`. Multiplying by `x` turns one lattice vector into
another of the same length, so a few stored values generate many vectors. The picture uses `x^2 + 1`, where
multiplying by `x` is a quarter turn and the lattice maps onto itself.

This structure is what makes the schemes compact. In November 2026 Anthropic published quasi-polynomial quantum
algorithms for module lattices over rings of this kind
([paper](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf)).
The authors describe the algorithms as asymptotic and not practical for ML-KEM or ML-DSA parameters.

## `cryptography-timeline.svg`

A static, deliberately simplified timeline. Entries for late 2026 reflect public statements as at 9 December 2026.
Claimed mathematical proofs are described as claimed; the weaknesses mentioned by OpenAI and Anthropic have not been
published, so they cannot be independently checked.

## `global-hybrid-share.svg`

The global scan, July against December 2026, drawn for dark backgrounds. Figures are from the
[qgrove](https://github.com/spinsphere/qgrove) results; "measured directly" is what that report calls edge-measurable.

## `hndl-five-gates.svg`

"Harvest now, decrypt later" as a sequence of five tests: access, storage, decryptability, shelf life and motive.
Redrawn for dark backgrounds from the Kaysec article
[Quantum Springtime](https://kaysec.spinsphere.xyz/quantum-springtime-harvest-now-decrypt-later-a-look-into-how-whos-actually-farming-your-encrypted-data/).

## December 2026 update: the paper's title, one phrase at a time

```
python3 generate_update.py
```

Ten more figures, used in the updated Kaysec article
[Nothing is broken yet. Move anyway.](https://kaysec.spinsphere.xyz/nothing-is-broken-yet-move-anyway/) (10 December
2026). The phrase-by-phrase structure follows Anastasia Marchenkova's video
[The Truth About Anthropic "Breaking Encryption": Is Quantum Dead?](https://www.youtube.com/watch?v=kWq9EZRaYmE);
the drawings and numbers are ours.

| File | Shows |
|---|---|
| `telephone-game.svg` | four rumours (23 Nov to 4 Dec 2026) against what was actually there |
| `title-2-quasi-polynomial.svg` | 2^(0.292n), n^3 and 2^((log n)^2): where they cross, and how constants move the crossing |
| `title-3-integral-lattices.svg` | whole-number dot products; shortest vector; lattice isomorphism |
| `title-4-module-lattices.svg` | unstructured (FrodoKEM, 9.6 to 21.5 KB public keys) against blocks (ML-KEM-512, 800 B) |
| `title-5-small-rank.svg` | ML-KEM k = 2, 3, 4; ML-DSA 4×4, 6×5, 8×7; Falcon rank 2; public-key sizes |
| `title-6-power-of-two.svg` | 256 halved eight times (the NTT); ML-KEM stops at pairs because q = 3329 |
| `title-7-cyclotomic-rings.svg` | multiplying by x modulo x^8 + 1: shift, wrap, flip the sign |
| `galactic-scale.svg` | doubling scale: SHA-1 collision ~2^63, a year of Bitcoin mining ~2^95, best attack on ML-KEM-512 ~2^118, atoms ~2^266, 2^1000 |
| `attack-knobs.svg` | ML-KEM adds blocks of fixed size; the November attack gains as blocks grow (CIRG) |
| `cryptography-timeline-r2.svg` | the timeline with 2016 and 2024 lattice results and 3 to 4 December 2026 added |

`lattice-4-structure.svg` is kept above but no longer used by the article.
