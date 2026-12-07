# NZ Critical Infrastructure PQC Readiness — 8 December 2026

**Scan date:** 8 December 2026
**Tool version:** `nzism-pqc-audit` v0.1.0
**Target list:** [`targets/nz/critical-infrastructure.csv`](../../targets/nz/critical-infrastructure.csv) — 118 entities across all seven DPMC essential service sectors
**Previous scan:** [2 June 2026](../2026-06-02/summary.md)
**Full write-up:** [Kaysec blog, kaysec.spinsphere.xyz](https://kaysec.spinsphere.xyz)

This file is a **sector-aggregated, non-attributable** summary of the scan. No individual entity is named. There is no origin honour roll for this scan; see [Corrections to earlier results](#corrections-to-earlier-results).

## Headline

- **Targets scanned:** 118
- **Successful scans:** 115
- **Handshake errors:** 3
- **TLS 1.3 support:** 106 (92.2%)
- **PQC hybrid (`X25519MLKEM768`) negotiated, same method as earlier scans:** **78 (67.8%)**
- **PQC negotiated with a browser-like handshake (new, December only):** **90 (78.3%)**
- **Behind a detected CDN:** 46 (40.0% of successful scans)

| Class | Endpoints | PQC negotiated | Rate |
|---|---|---|---|
| CDN detected | 46 | 40 | **87.0%** |
| No CDN detected | 69 | 38 | **55.1%** |

## Change vs June 2026

| Metric | June 2026 | December 2026 | Change |
|---|---:|---:|---:|
| Successful scans | 115 | 115 | 0 |
| Handshake errors | 3 | 3 | 0 |
| TLS 1.3 | 106 (92.2%) | 106 (92.2%) | 0 |
| PQC negotiated | 60 (52.2%) | 78 (67.8%) | **+18** |
| Behind a detected CDN | 41 (35.7%) | 46 (40.0%) | +5 |
| PQC, CDN detected | 35 | 40 | +5 |
| PQC, no CDN detected | 25 | 38 | +13 |
| No PQC, CDN detected | 6 | 6 | 0 |
| No PQC, no CDN detected | 49 | 31 | −18 |

Eighteen targets gained PQC and none lost it.

## Trend

| Scan | Targets | Successful | TLS 1.3 | PQC |
|---|---:|---:|---:|---:|
| 21 March 2026 | 72 | 70 | 61 (87.1%) | not measurable |
| 14 April 2026 | 118 | 116 | 107 (92.2%) | 61 (52.6%) |
| 2 June 2026 | 118 | 115 | 106 (92.2%) | 60 (52.2%) |
| 8 December 2026 | 118 | 115 | 106 (92.2%) | 78 (67.8%) |

The March build could not negotiate ML-KEM, so its 0% PQC figure is not a measurement.

## Sector breakdown

| Sector | Targets | Successful | PQC (June) | PQC (Dec) | CDN detected | No CDN detected | PQC browser-like (Dec) | Errors |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Communications & Data | 18 | 18 | 10 | 10 (55.6%) | 8 | 2 | 10 (55.6%) | 0 |
| Defence | 6 | 6 | 5 | 5 (83.3%) | 2 | 3 | 6 (100%) | 0 |
| Drinking Water & Wastewater | 9 | 9 | 3 | 6 (66.7%) | 3 | 3 | 6 (66.7%) | 0 |
| Energy | 30 | 29 | 14 | 24 (82.8%) | 13 | 11 | 25 (86.2%) | 1 |
| Finance | 14 | 14 | 7 | 7 (50.0%) | 3 | 4 | 14 (100%) | 0 |
| Health | 16 | 14 | 11 | 11 (78.6%) | 0 | 11 | 11 (78.6%) | 2 |
| Transport | 25 | 25 | 10 | 15 (60.0%) | 11 | 4 | 18 (72.0%) | 0 |
| **Total** | **118** | **115** | **60** | **78 (67.8%)** | **40** | **38** | **90 (78.3%)** | **3** |

Percentages are of successful scans. "CDN detected" and "No CDN detected" split the December PQC results.

## Browser-like handshake

The scanner supports `X25519MLKEM768` but lists it last and sends an X25519 key share first. Servers that accept the offered share are recorded as classical even though they support the hybrid. Current browsers offer the hybrid first.

A second December pass used the same scanner with the rustls `prefer-post-quantum` feature enabled in `Cargo.toml`, cross-checked with OpenSSL 3.5. The two agreed on every target. Twelve more targets negotiated PQC and none was lost.

Use 67.8% to compare with April and June, and 78.3% to describe what a current browser gets. There is no browser-like figure for earlier scans.

## CDN provider PQC coverage

| CDN provider (header detection) | June | December | December, browser-like |
|---|---:|---:|---:|
| Cloudflare | 28 of 29 | 32 of 33 | 32 of 33 |
| AWS CloudFront | 3 of 4 | 4 of 5 | 4 of 5 |
| Imperva | 4 of 4 | 4 of 4 | 4 of 4 |
| Fastly | 0 of 4 | 0 of 4 | 3 of 4 |

The fourth Fastly-fronted target negotiates TLS 1.2 only. Header detection does not catch Akamai: eight targets resolve to its network, none flagged. All eight are classical on the scanner method and negotiate PQC browser-like.

## "No CDN detected" is not "self-operated"

Of the 38 December PQC results with no CDN detected, by the network address they resolved to:

| Where the connection terminates | Results |
|---|---:|
| One shared redirect service used by the health sector | 11 |
| Imperva's network, no recognised header | 8 |
| Website builder or application platform | 6 |
| Other hosting or cloud | 13 |

## Key exchange groups (scanner method)

| Key exchange group | Count | TLS 1.3 | TLS 1.2 |
|---|---:|---:|---:|
| `X25519MLKEM768` | 78 | 78 | 0 |
| `X25519` | 29 | 27 | 2 |
| `secp256r1` | 7 | 0 | 7 |
| `secp384r1` | 1 | 1 | 0 |

## Certificates (December only)

| Key type | Server certificate | Issuing CA |
|---|---:|---:|
| RSA 2048 | 58 | 58 |
| RSA 3072 | 0 | 6 |
| RSA 4096 | 11 | 4 |
| RSA, size not observed | 0 | 3 |
| ECDSA P-256 | 44 | 26 |
| ECDSA P-384 | 2 | 18 |
| ML-DSA / SLH-DSA | 0 | 0 |

| Sector | Successful | ECDSA server certificate | ECDSA issuing CA |
|---|---:|---:|---:|
| Communications & Data | 18 | 7 | 7 |
| Defence | 6 | 0 | 0 |
| Drinking Water & Wastewater | 9 | 3 | 3 |
| Energy | 29 | 14 | 14 |
| Finance | 14 | 7 | 5 |
| Health | 14 | 0 | 0 |
| Transport | 25 | 15 | 15 |

This is the certificate served to a modern client; a server may also hold others. Root certificates were not examined. Both RSA and elliptic curve keys are vulnerable to Shor's algorithm on a sufficiently large quantum computer.

## Scan errors

| Sector | Error | Note |
|---|---|---|
| Energy | HandshakeFailure | Same as June. Bare domain fails; the `www` site works. |
| Health | Timeout | Same as June. Domain appears retired. |
| Health | UnrecognisedName | Same as June. Domain appears retired. |

All three persisted across three retries and a second full pass. Nineteen other targets redirect to a different domain (14 of them in health). The target list is unchanged for comparability.

## Corrections to earlier results

- **21 March:** the 0% PQC figure reflected a scanner without ML-KEM support.
- **April and June, Fastly:** the reported absence of PQC was a product of the handshake order. In December, 3 of 4 negotiate it when offered first.
- **April and June, "origin" PQC:** results with no CDN detected were described as self-operated infrastructure. That is not established. The June increase in health was largely one shared redirect service counted eleven times. The April and June origin honour rolls should not be relied on.
- **June summary:** the sector table total shows 60 as 51.7% (it is 52.2% of successful scans, 50.8% of all targets), and the key exchange table labels some TLS 1.3 results as TLS 1.2.
- **`cdn_rate` in `summary.json`:** June's file uses successful scans as the denominator; April's, and this one as produced by `scripts/build-summary.py`, use all targets (46 of 118 = 0.3898).

## Methodology

One TLS handshake to port 443 of each target's listed domain, offering key exchange groups including `X25519MLKEM768`, recording what the server negotiates. CDN fingerprinting uses HTTP response headers without following redirects. Full methodology at [`targets/nz/README.md`](../../targets/nz/README.md).

**This measures whether a publicly-reachable TLS front door negotiates a hybrid post-quantum key exchange.** It does not measure internal cryptography, data at rest, SSH, key management or application-layer cryptography.

## Raw data

Machine-readable: [`summary.json`](summary.json)
