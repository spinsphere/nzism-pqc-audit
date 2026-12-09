# Nothing is broken yet. Move anyway.

*Archived copy of <https://kaysec.spinsphere.xyz/nothing-is-broken-yet-move-anyway/>, published by Kaysec on 2026-12-08. Snapshot taken 2026-12-10. The live page is the canonical version.*

*In a fortnight, the internet heard that AI had solved the most famous problem in mathematics, broken RSA and proved P = NP. Some of that was claimed, some was garbled, and one part is serious enough that governments changed their tone. Here is what happened in plain language, what the new lattice mathematics does and doesn’t do to post-quantum cryptography, and what we found when we rescanned New Zealand’s critical infrastructure, including where our own earlier numbers were wrong.*

## The short version

- **No public break of RSA or elliptic curves has been shown.** But the US government says AI companies have disclosed discoveries that affect some cryptography in use today. The algorithms have not been named.
- **The headline post-quantum result is theoretical.** It is a quantum attack on the kind of mathematics behind ML-KEM and ML-DSA, and it is not practical against either standard.
- **New Zealand’s National Cyber Security Centre (NCSC) is not advising urgent action,** and is advising preparation.
- **Our December rescan found real progress:** hybrid post-quantum key exchange on 67.8% of critical infrastructure front doors, up from 52.2% in June, and 78.3% when asked the way a current browser asks.
- **We got some things wrong in April and June.** The corrections are below.
- **Don’t picture everything you’ve ever sent being read.** As we argued in [Quantum Springtime](../2026-08-06-quantum-springtime-harvest-now-decrypt-later/README.md), recorded-traffic risk is real but narrow.

## Two thousand years in one picture

Cryptography is the history of people finding a puzzle that is easy for friends and hard for everyone else, until somebody gets better at the puzzle.

[![Timeline of cryptography from the Caesar cipher to the 2030 and 2035 retirement dates for RSA and elliptic curves](assets/cryptography-timeline.svg)](assets/cryptography-timeline.svg)

A simplified timeline. Hollow circles are dates still ahead. On a phone, swipe sideways or tap to enlarge.

## What actually happened

### First, the mathematics

Through the second half of 2026, OpenAI and Anthropic released a run of results produced by their AI models. Many came with proofs written in Lean (a language in which a computer checks each logical step). A computer check is strong evidence that a proof follows from its stated assumptions. It is not the same as mathematicians having understood and accepted it.

- **26 October:** both labs [claimed to refute the Exponential Time Hypothesis](https://github.com/anthropics/formal-math), a long-held assumption about how slow certain logic puzzles must be ([OpenAI’s log](https://github.com/openai/math/blob/main/history.md)). The new methods are faster than expected, and still nowhere near fast.
- **20 November:** an Anthropic mathematician, Levent Alpöge, [announced a proof of the Riemann Hypothesis](https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/), found with Claude. Independent researchers re-ran the machine check. The hypothesis is about how prime numbers are spread out, and primes sound like RSA, but proving it hands nobody a way to break a key.
- **23 November:** both labs posted proofs that **VP is not VNP**, a question about which algebraic formulas can be computed efficiently. It is a cousin of the famous P versus NP problem, not the same thing. Anthropic’s own notes say it [does not settle P vs NP](https://github.com/anthropics/formal-math/tree/main/vp-vnp).

**P versus NP** asks whether every puzzle whose answer is quick to check is also quick to solve. Most experts believe not. If someone proved otherwise, with a practical method, RSA, elliptic curves *and* post-quantum cryptography would all be in trouble. Nobody has.

### Then the telephone game

Somewhere between “VP is not VNP” and social media, the ≠ became an =. On 25 November the computer scientist Scott Aaronson wrote that he was [“virtually certain, from multiple reliable sources”](https://scottaaronson.blog/?p=10379) that AI labs were sitting on cryptography “bombshells”, while saying he was much less sure what they were. Over the following days the story grew into claims that RSA-2048 had been broken, [reported by RNZ on 1 December](https://www.rnz.co.nz/news/world/2926202/rumours-of-encryption-breakthrough-spark-alarm) as rumour, with Elon Musk saying he had heard it from a few people. Anastasia Marchenkova’s [“Eight Days of Telephone”](https://quantumfrontier.substack.com/p/eight-days-of-telephone-how-ai-proved) traces how the whole thing mutated.

The best detail: someone published a cryptographic fingerprint of a forthcoming paper’s title, to prove they knew it without revealing it. Others [recovered the title by guessing](https://scottaaronson.blog/?p=10405), with AI help. A secret, however long, is only as safe as it is hard to guess.

### The blog that lit the fuse

[Scott Aaronson’s blog](https://scottaaronson.blog/?p=10405) became the place people refreshed. Two days after the “bombshells” post, he wrote that the coming theoretical breakthrough [“will not lead to imminent danger for any currently deployed cryptosystems”](https://scottaaronson.blog/?p=10387). That travelled less far. He took a great deal of criticism for feeding the rumours, and answered it on 30 November: “My crime was basically that I refused to lie when asked directly about the subject by commenters on this blog”. He also said he regretted that working in an information void had caused him to miss key technical points.

His complaint deserves a hearing. A result shared with a circle of experts for weeks, while the public gets hints, invites exactly this. His suggestion: publish everything at once, or tell almost nobody. By 2 December he had a name for the episode, the [“quasi-cryptocalypse”](https://scottaaronson.blog/?p=10425).

### Enter the review group

On 29 November a bare new website appeared: the [Cryptography Incident Review Group](https://cirg.org/) (CIRG), 21 academic and industry cryptographers who say they aim to “review and help navigate cryptanalytic advances”, advising on how to disclose a break, tell those affected and plan for resilience. Members serve in a personal capacity and include Dan Boneh, Matthew Green, Nadia Heninger, Chris Peikert and Vinod Vaikuntanathan. An Anthropic security engineer (not a member) [shared the link](https://quantumfrontier.substack.com/p/eight-days-of-telephone-how-ai-proved) with no context, and many readers took a group for handling cryptographic breaks as proof that one had happened. It had not. Anthropic had [briefed several of its members on 16 November](https://cirg.org/statements/1/) about the lattice work, and the group published its assessment the day the paper came out.

### Then the grown-ups spoke

- **30 November:** Anthropic published its lattice papers (more below). The first thing to surface from the rumours was real mathematics with no practical effect on deployed systems.
- **2 December:** the US Office of the National Cyber Director, NSA and CISA [said](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf) AI companies had “disclosed discoveries that impact the security of some cryptography currently in use”, and assessed that these “do not present an immediate and widespread threat”. The NSA separately urged owners of US national security systems to move to post-quantum cryptography immediately.
- **3 and 4 December:** Australia’s ASD [urged action now](https://www.cyberdaily.au/security/14537-cyber-agencies-and-big-tech-agree-the-time-for-post-quantum-cryptography-is-now), and New Zealand’s NCSC [published guidance](https://www.ncsc.govt.nz/protect-your-organisation/preparing-for-post-quantum-cryptography/).
- **5 December:** OpenAI and Anthropic [jointly confirmed](https://openai.com/index/joint-statement-recent-advances-cryptography/) that they had each found weaknesses “in the underlying mathematics” of some internet cryptography. They say NIST’s post-quantum standards are not affected, the weaknesses are unrelated to the lattice papers, and they are not publishing their methods.
- **6 December:** Reuters [reported, citing unnamed sources](https://www.cnbc.com/2026/12/06/nsa-ai-restrictions-cryptography.html), that the NSA is weighing restrictions on AI cryptography research and that labs had paused it.

Which cryptography? Officially, nobody has said. Several experts suspect 256-bit elliptic curves, the family behind much of today’s web security, and Bruce Schneier has written that [a reliable source told him P-256 “was broken”](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html), adding that he had no details and that to a cryptographer “broken” does not mean what it means to most people: weaker than expected, not necessarily exploitable. Treat that as unconfirmed. There was also a rumour that OpenAI had proved that ordinary computers can efficiently do anything quantum computers can; [OpenAI researchers denied it](https://the-decoder.com/openai-denies-martin-shkrelis-unsupported-claim-of-a-pbqp-proof-that-could-threaten-rsa-and-bitcoin-encryption/).

| What you rely on                               | Where it stood on 9 December                                                                                 |
|------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| RSA                                            | No public break. Still falls to a large future quantum computer.                                             |
| Elliptic curves (ECDH, ECDSA, Ed25519, X25519) | The area of most speculation. No official confirmation. Also falls to a large quantum computer.              |
| ML-KEM and ML-DSA                              | Theoretical advances published against their family of mathematics. Nothing practical against the standards. |
| SLH-DSA (hash-based signatures), AES, SHA-2    | Nothing published that affects deployed versions.                                                            |

## The part that touches post-quantum

NIST’s two main replacements, **ML-KEM** (for agreeing keys) and **ML-DSA** (for signatures), are built on **lattices**: regular grids of points, in hundreds of dimensions. You don’t need the algebra to get the idea. Four pictures will do. Each loops.

### 1. The puzzle

![Animation: two pairs of arrows generate the same grid; finding the closest point is easy with short arrows and misleading with long skewed ones](assets/lattice-1-closest-point.svg)

The same grid can be described by helpful arrows or unhelpful ones. A hidden shortcut like this is the intuition behind a private key; the real ML-KEM secret is a set of small numbers.

### 2. Hiding a message (ML-KEM)

![Animation: a bit on a circular number line is masked, then unmasked with the private key and read despite a little noise](assets/lattice-2-ml-kem.svg)

ML-KEM adds deliberate noise. With the private key the noise stays small enough to ignore; without it, the result looks random.

### 3. Signing without leaking (ML-DSA)

![Animation: random points shifted by a secret; only those inside a central box are published, so the secret does not show](assets/lattice-3-ml-dsa.svg)

ML-DSA throws away any attempt that would hint at the key, and tries again. This picture is simplified: the real checks are in many dimensions.

### 4. The shortcut, and the catch

![Animation: one arrow turned a quarter turn gives a second; the grid they make maps onto itself when rotated](assets/lattice-4-structure.svg)

These lattices are **structured**: a few stored arrows generate the rest. That is why keys are around a kilobyte or two instead of vastly larger.

### What the November paper does

The paper is titled, with admirable candour, [*Galactic quasi-polynomial quantum algorithms for integral and module lattices*](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf). Translated:

- **Quantum:** it needs a large quantum computer. It does nothing for an attacker with ordinary ones.
- **Quasi-polynomial:** as the structured pieces get bigger, the work grows far more slowly than the exponential growth everyone assumed, though faster than a truly efficient (polynomial) method. That is a big theoretical step.
- **Module lattices over power-of-two cyclotomic rings:** the structured family in picture 4, which is the family ML-KEM and ML-DSA use.
- **Galactic:** the advantage only appears at sizes nobody will ever use. The authors say the algorithms “are not practical for the parameter sets of ML-KEM and ML-DSA”.

The [review group’s assessment](https://cirg.org/statements/1/) agrees, and adds the scale: even 2¹⁰⁰⁰ quantum operations (a number about 300 digits long) would fall far short of what the attack needs against the smallest versions. It also notes that the speed-up applies as the structured pieces grow, while ML-KEM and ML-DSA get stronger by using more pieces of a fixed size. The UK’s NCSC says the work [does not threaten the deployed standards](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research).

It is still not nothing. Aaronson, for one, wrote that he is [“deeply uncomfortable with any cryptosystem whose security rests only on constant factors”](https://scottaaronson.blog/?p=10405), because very large constants are often later reduced. The same review notes separate, slightly faster-than-before *ordinary-computer* attacks on structured lattices that build on OpenAI’s 3-SAT result; these are theoretical too. The group says it is reasonable to expect the attack to be improved, and recommends carrying on with the migration, choosing the highest security level each application can support, combining schemes that rest on different mathematics, and building systems whose algorithms can be swapped. Delaying would only prolong reliance on RSA and elliptic curves, which need far less to break.

We have been here in a smaller way: in July, [AI-assisted analysis weakened HAWK](https://kaysec.spinsphere.xyz/a-candidate-falls-what-claude-found-in-hawk/), a lattice signature candidate nobody had deployed, and it was withdrawn. The lesson then and now is **crypto-agility** (the ability to change algorithms without rebuilding the system).

## Keep it in proportion: harvest now, decrypt later

Behind most of the urgency sits one phrase: **harvest now, decrypt later** (HNDL), recording encrypted traffic today to read once the machine, or the mathematics, allows. In August we tested that claim rather than repeating it, in [**Quantum Springtime**](../2026-08-06-quantum-springtime-harvest-now-decrypt-later/README.md). The conclusion: “The threat is real but narrow.” If you read one other thing alongside this, read that.

![Five gates: access, storage, decryptability, shelf life and motive](assets/hndl-five-gates.svg)

Every recorded byte has to get through all five. From [Quantum Springtime](../2026-08-06-quantum-springtime-harvest-now-decrypt-later/README.md).

An eavesdropper has to reach the traffic, afford to keep it, spend a separate quantum computation on each modern session, find the contents still worth something years later, and care enough to bother. For much of the internet the threat dies on storage cost or shelf life. What survives is the smaller pile that still matters in decades: diplomatic and defence material, biometric and genomic data, and other long-lived secrets. The same article points to a quieter problem, encrypted data already sitting in somebody else’s store, which no new handshake protects.

One caveat that August could not include: that analysis assumed a quantum computer was the thing worth waiting for. If any of the undisclosed weaknesses turns out to be practical on ordinary computers, the third gate gets easier. Nobody outside the labs and governments can say today, and the other four gates still stand.

## The NZ read

### What New Zealand is saying

- **NCSC, 4 December.** “At this stage, we are [not advising organisations to take urgent action](https://www.ncsc.govt.nz/news/preparing-for-post-quantum-cryptography/) or responding to an immediate threat.” Its [guidance](https://www.ncsc.govt.nz/protect-your-organisation/preparing-for-post-quantum-cryptography/) is concrete: name a post-quantum lead, treat it as an organisational risk, inventory your cryptography and improve agility. It singles out organisations that hold high-value information or run critical systems. [Reseller News](https://www.reseller.co.nz/article/4257106/ncsc-nz-doubles-down-on-post-quantum-cryptography-transition.html) covered it on 7 December.
- **The government strategy** already names the risk. The [Cyber Security Strategy 2026–30](https://www.dpmc.govt.nz/sites/default/files/2026-02/nz-cyber-security-strategy-2026-30.pdf) warns quantum computing could turn “today’s secure communications into tomorrow’s open books”, and the [action plan](https://www.dpmc.govt.nz/sites/default/files/2026-02/nz-cyber-security-action-plan-2026-27.pdf) gives the NCSC a task on quantum-resistant cryptographic material.
- **The critical infrastructure proposals** published alongside them [do not mention cryptography](https://www.dpmc.govt.nz/sites/default/files/2026-03/nz-cyber-security-discussion-doc-feb-2026-v2.pdf). We [said so in our submission](https://kaysec.spinsphere.xyz/we-submitted-to-the-dpmc-critical-infrastructure-consultation-heres-what-we-said/), and nothing since has changed our view.
- **Readiness was already a concern.** In May, [RNZ reported](https://www.rnz.co.nz/news/political/594378/government-told-to-prepare-for-quantum-computers-able-to-break-encryption) a 2025 government security report finding agencies were not giving cyber security and emerging technology enough time or money, and the NCSC saying it was widening the approved algorithm list to include post-quantum ones.
- **There is still [no New Zealand deadline](https://kaysec.spinsphere.xyz/does-new-zealand-have-a-post-quantum-deadline/).** [NZISM section 2.4](https://kaysec.spinsphere.xyz/what-is-nzism-2-4/) asks agencies to prepare. Australia is aiming at 2030, the UK wants high-priority systems migrated by 2031, and [NIST’s final roadmap](https://kaysec.spinsphere.xyz/nist-ir-8547-is-final-2030-is-now-a-date-not-a-mood/) deprecates RSA and elliptic curves after 2030. Germany’s financial regulator now [expects a migration roadmap by mid-2027](https://quantumzeitgeist.com/bafin-banks-need-action-cryptography/) from the firms it supervises.

The sensible reading of “no urgent action” is *do not panic-replace things*. It is not *do nothing*. The work that takes years (finding your cryptography) is the same whether the next surprise is quantum, mathematical or a browser deadline. We [argued last month](https://kaysec.spinsphere.xyz/stop-counting-qubits-start-counting-board-meetings/) for counting board meetings rather than qubits. There are now fewer comfortable ones left.

### What our December rescan found

On 8 December we rescanned the same 118 critical infrastructure targets as in [June](https://kaysec.spinsphere.xyz/seven-weeks-later-nz-critical-infrastructure-pqc-the-june-2026-update/), with the same scanner. **PQC** below means one thing: the server completed a hybrid key exchange (`X25519MLKEM768`, classical and post-quantum together). That protects recorded traffic against [harvest now, decrypt later](../2026-08-06-quantum-springtime-harvest-now-decrypt-later/README.md). It says nothing about certificates, internal systems or stored data.

[![June to December 2026: PQC rose from 52.2 to 67.8 per cent; TLS 1.3 unchanged at 92.2 per cent](assets/nz-1-june-december.svg)](assets/nz-1-june-december.svg)

Like-for-like. Eighteen targets gained post-quantum key exchange and none lost it. On a phone, swipe sideways or tap to enlarge.

- **The gains are concentrated:** Energy (+10), Transport (+5) and Drinking Water and Wastewater (+3). The other four sectors did not move on this measure.
- **Platforms did much of it.** Five of the 18 came with a move behind a content delivery network (CDN). Seven of the other 13 sit with a single New Zealand hosting provider.
- **TLS 1.3 has not moved all year.** The same nine targets are limited to TLS 1.2, which cannot do post-quantum key exchange at all.

[![PQC by sector, June against December](assets/nz-2-sectors.svg)](assets/nz-2-sectors.svg)

By sector. Our scanner method, which under-counts; see the next chart. On a phone, swipe sideways or tap to enlarge.

### How you ask changes the answer

Our scanner offered the classical option first. Many servers simply accept the first thing offered, and we recorded them as having no post-quantum support. Current browsers lead with the hybrid. Asked that way, the same targets on the same day gave **78.3%** (90 of 115), and Finance went from 50% to 100%. Compare 67.8% with June; use 78.3% to describe today. We have no browser-like figure for June, so there is no valid change to quote for it.

[![December results by sector with the scanner method and a browser-like handshake](assets/nz-3-two-handshakes.svg)](assets/nz-3-two-handshakes.svg)

Both are real measurements of different things. On a phone, swipe sideways or tap to enlarge.

### The certificates have not started

None of the certificates we saw is post-quantum: 69 targets presented RSA server certificates and 46 elliptic curve ones. That is expected, since publicly trusted post-quantum certificates are not generally available, and [they bring their own problems](https://kaysec.spinsphere.xyz/the-10-kb-and-40-kb-cliffs-pqc-certificate-bloat-as-a-network-problem/).

[![Certificate key types: 69 RSA, 46 elliptic curve, no post-quantum](assets/nz-4-certificates.svg)](assets/nz-4-certificates.svg)

Authentication is still entirely classical. On a phone, swipe sideways or tap to enlarge.

**One date to act on.** Chrome plans to [stop trusting certificate chains containing a P-256 certificate-authority key](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o) from **15 March 2027**. On 8 December, at least 26 of the 115 targets were using a certificate issued by a P-256 authority. This does not mean those sites will break: most certificates are replaced well before then. It does mean someone should check that the replacement comes from a different chain.

### Corrections to our earlier reports

We rechecked our own work while rescanning. The headline counts in [April](https://kaysec.spinsphere.xyz/nz-critical-infrastructure-post-quantum-security-readiness-assessment/) and [June](https://kaysec.spinsphere.xyz/seven-weeks-later-nz-critical-infrastructure-pqc-the-june-2026-update/) reproduce from the raw data. Some of what we said they meant does not hold.

| What we said or implied                                                                             | What the data supports                                                                  |
|-----------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| Fastly-fronted targets had none                                                                     | Wrong. Three of four negotiate it when it is offered first.                             |
| Half of finance lacked it                                                                           | In December all 14 negotiate it browser-like. Our method could not see this.            |
| Results with no CDN detected were organisations running their own post-quantum TLS                  | Not established. Many end on third-party networks or platforms.                         |
| Health entities had revealed self-hosted capability in June                                         | Eleven results are one shared redirect service: one configuration counted eleven times. |
| The scanner connects as a browser would                                                             | It offers the same options in a different order, and the order matters.                 |
| Which named organisations did or did not run their own post-quantum TLS, including banks and telcos | Unreliable. Please don’t rely on any of those lists or comparisons.                     |

Our [April DPMC submission](https://kaysec.spinsphere.xyz/we-submitted-to-the-dpmc-critical-infrastructure-consultation-heres-what-we-said/) drew on the same method, so these caveats apply to its figures too. Several of our posts between May and November repeated these claims; please disregard them there as well. This update has no honour roll, and we report sectors rather than organisations. There are also three smaller errors in the June report: 16 of 17 Imperva-fronted targets were described as health, where the April data shows 12; a total of 60 was shown as 51.7% rather than 52.2%; and some TLS 1.3 key exchange results were labelled TLS 1.2.

### The wider web

We also repeated our July survey of 116,589 domains from Cloudflare’s network. Hybrid post-quantum key exchange rose from 61.6% to **73.6%** of TLS 1.3 endpoints. Excluding the sites we cannot measure that way (mostly those behind Cloudflare, nearly all already hybrid), it rose from 35.4% to **55.7%**. Large platforms account for much of it. (These July figures count each domain once, so they differ slightly from the 61.1% and 35.5% we quoted earlier.) We saw no post-quantum certificates anywhere.

[![Hybrid post-quantum key exchange July against December 2026 across 116,589 domains](assets/global-hybrid-share.svg)](assets/global-hybrid-share.svg)

A different target list and method from the New Zealand scan, so don’t compare the two directly. On a phone, swipe sideways or tap to enlarge.

Two other recent studies point the same way. A [UK scan by the encryption vendor DuoKey](https://quantumzeitgeist.com/cdn-providers-post-quantum-key-exchange/) on 27 November reported ML-KEM at 96% behind large content delivery networks and 31% elsewhere. And email lags the web: a [December preprint scanning mail servers](https://arxiv.org/abs/2612.10319) found support up more than fivefold in 2026, yet still under 9% of TLS 1.3 mail endpoints, and that what the sender offers first matters there too. Their research, not ours.

## What to do before the next headline

- **Appoint someone.** The NCSC’s first recommendation, and the cheapest.
- **Turn on hybrid key exchange, and test it yourself** with a current client. Move TLS 1.2-only services first.
- **Check your certificate chains** against Chrome’s March 2027 change.
- **Inventory what uses public-key cryptography,** including VPNs, SSH, email, code signing, identity and machine-to-machine links. Our scans see none of these.
- **Ask suppliers for dates in writing,** and whether they can change algorithms, not just which ones they use now.
- **Start with long-lived data.** Work out what must stay secret for decades. For most organisations that is a short list; move it first, then the rest at a sensible pace ([why](../2026-08-06-quantum-springtime-harvest-now-decrypt-later/README.md)).

Nobody official is asking you to panic this week. The past fortnight showed how little warning you may get next time.

## Method and limits

One TLS handshake to port 443 of one primary domain per organisation, from one location, on one day. It says nothing about systems behind the front door. CDN detection reads web server headers and misses some providers. The certificate and browser-like measurements are new in December. Code and sector-level results are on [GitHub](https://github.com/spinsphere/nzism-pqc-audit). The news picture was checked on 9 December 2026 and is changing daily; claims about unpublished findings cannot be independently verified.

## References

1.  ONCD, NSA and CISA. Joint statement on recent advances in cryptographic and cybersecurity capabilities, 2 December 2026. [https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf)
2.  OpenAI and Anthropic. Joint statement on recent advances in cryptography, 5 December 2026. [https://openai.com/index/joint-statement-recent-advances-cryptography/](https://openai.com/index/joint-statement-recent-advances-cryptography/)
3.  Anthropic. Galactic quasi-polynomial quantum algorithms for integral and module lattices, November 2026. [https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf)
4.  Cryptography Incident Review Group. Initial assessment of Anthropic’s findings on lattice cryptography, 30 November 2026. [https://cirg.org/statements/1/](https://cirg.org/statements/1/)
5.  UK NCSC. Statement on recent post-quantum cryptography research, 1 December 2026. [https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)
6.  NCSC New Zealand. Preparing for post-quantum cryptography (guidance), 4 December 2026. [https://www.ncsc.govt.nz/protect-your-organisation/preparing-for-post-quantum-cryptography/](https://www.ncsc.govt.nz/protect-your-organisation/preparing-for-post-quantum-cryptography/)
7.  NCSC New Zealand. Preparing for post-quantum cryptography (news), 4 December 2026. [https://www.ncsc.govt.nz/news/preparing-for-post-quantum-cryptography/](https://www.ncsc.govt.nz/news/preparing-for-post-quantum-cryptography/)
8.  DPMC. New Zealand’s Cyber Security Strategy 2026–30, February 2026. [https://www.dpmc.govt.nz/sites/default/files/2026-02/nz-cyber-security-strategy-2026-30.pdf](https://www.dpmc.govt.nz/sites/default/files/2026-02/nz-cyber-security-strategy-2026-30.pdf)
9.  Chrome Root Program. Chrome will soon block certificate chains that include P-256 CA keys, December 2026. [https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o)
10. Scott Aaronson. Shtetl-Optimized, 25 November 2026. [https://scottaaronson.blog/?p=10379](https://scottaaronson.blog/?p=10379)
11. Scott Aaronson. Now it can be told, Shtetl-Optimized, 30 November 2026. [https://scottaaronson.blog/?p=10405](https://scottaaronson.blog/?p=10405)
12. Scott Aaronson. Shtetl-Optimized, 27 November 2026. [https://scottaaronson.blog/?p=10387](https://scottaaronson.blog/?p=10387)
13. Scott Aaronson. Two podcasts about the quasi-cryptocalypse, 2 December 2026. [https://scottaaronson.blog/?p=10425](https://scottaaronson.blog/?p=10425)
14. Cryptography Incident Review Group. Home page and members, accessed 9 December 2026. [https://cirg.org/](https://cirg.org/)
15. Scientific American. Anthropic mathematician proves Riemann hypothesis, 20 November 2026. [https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/](https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/)
16. Simon McCorkindale. Quantum Springtime: harvest now, decrypt later. Kaysec, 6 August 2026. [https://kaysec.spinsphere.xyz/quantum-springtime-harvest-now-decrypt-later-a-look-into-how-whos-actually-farming-your-encrypted-data/](../2026-08-06-quantum-springtime-harvest-now-decrypt-later/README.md)
17. Anastasia Marchenkova. Eight days of telephone, 30 November 2026. [https://quantumfrontier.substack.com/p/eight-days-of-telephone-how-ai-proved](https://quantumfrontier.substack.com/p/eight-days-of-telephone-how-ai-proved)
18. Pete Shadbolt. Panic! at the crypto, 6 December 2026. [https://peteshadbolt.co.uk/writing/panic-at-the-crypto/](https://peteshadbolt.co.uk/writing/panic-at-the-crypto/)
19. Md. Sultanul Arifin and co-author. Who chooses post-quantum? Hybrid key exchange on inbound SMTP, arXiv preprint, December 2026. [https://arxiv.org/abs/2612.10319](https://arxiv.org/abs/2612.10319)

*Kaysec is the post-quantum security practice of [Spinsphere](https://spinsphere.xyz/), a New Zealand-based quantum technology company. We help NZ organisations with cryptographic inventory, HNDL risk assessment, TLS configuration auditing, and PQC migration planning. [Get in touch](https://spinsphere.xyz/contact).*

*Claude, made by Anthropic, was used to assist the research, visuals and writing of this article. Anthropic is one of the companies this article reports on.*

***If it lives long, protect it.***

See the [readiness snapshot](https://kaysec.spinsphere.xyz/#theme-services), or run the [free external posture check](https://kaysec.spinsphere.xyz/welcome/).
