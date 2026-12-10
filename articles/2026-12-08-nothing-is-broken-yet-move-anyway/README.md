# Nothing is broken yet. Move anyway.

*Archived copy of <https://kaysec.spinsphere.xyz/nothing-is-broken-yet-move-anyway/>, published by Kaysec on 2026-12-08 (last updated 2026-12-10). Snapshot taken 2026-12-10. The live page is the canonical version.*

***Updated 10 December 2026.** Since we published, Anastasia Marchenkova has released a video, [The Truth About Anthropic “Breaking Encryption”: Is Quantum Dead?](https://www.youtube.com/watch?v=kWq9EZRaYmE), which walks through the whole fortnight and reads the lattice paper’s title one phrase at a time. We have rebuilt our post-quantum section along the same lines, with a new picture for each phrase and a calculator for what “galactic” means, and added events we had left out: a false rumour that briefly took as much as a fifth off Bitcoin’s price, Bitcoin developers’ turn to post-quantum signatures, and the backlash among cryptographers. Our scan results and conclusions are unchanged. Thank you, Anastasia.*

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

[![Timeline of cryptography from the Caesar cipher to the 2030 and 2035 retirement dates for RSA and elliptic curves](assets/cryptography-timeline-r2.svg)](assets/cryptography-timeline-r2.svg)

A simplified timeline. Hollow circles are dates still ahead. On a phone, swipe sideways or tap to enlarge.

## What actually happened

### First, the mathematics

Through the second half of 2026, OpenAI and Anthropic released a run of results produced by their AI models. Many came with proofs written in Lean (a language in which a computer checks each logical step). A computer check is strong evidence that a proof follows from its stated assumptions. It is not the same as mathematicians having understood and accepted it.

- **26 October:** both labs [claimed to refute the Exponential Time Hypothesis](https://github.com/anthropics/formal-math), a long-held assumption about how slow certain logic puzzles must be ([OpenAI’s log](https://github.com/openai/math/blob/main/history.md)). The new methods are faster than expected, and still nowhere near fast.
- **20 November:** an Anthropic mathematician, Levent Alpöge, [announced a proof of the Riemann Hypothesis](https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/), found with Claude. Independent researchers re-ran the machine check. The hypothesis is about how prime numbers are spread out, and primes sound like RSA, but proving it hands nobody a way to break a key.
- **23 November:** both labs posted proofs that **VP is not VNP**, a question about which algebraic formulas can be computed efficiently. It is a cousin of the famous P versus NP problem, not the same thing, and it points the other way: it says certain formulas have *no* efficient shortcut. Anthropic’s own notes say it [does not settle P vs NP](https://github.com/anthropics/formal-math/tree/main/vp-vnp).

**P versus NP** asks whether every puzzle whose answer is quick to check is also quick to solve. Most experts believe not. If someone proved otherwise, with a practical method, RSA, elliptic curves *and* post-quantum cryptography would all be in trouble. Nobody has.

**BQP** is the set of problems a quantum computer can solve efficiently, such as factoring with Shor’s algorithm. A proof that P = BQP would mean an ordinary computer could do anything a quantum computer can, and RSA and elliptic curves would fall without waiting for quantum hardware. Nobody has proved that either, though for one Friday in December the markets thought somebody had (below).

### Then the telephone game

Somewhere between “VP is not VNP” and social media, the ≠ became an =. On 25 November the computer scientist Scott Aaronson wrote that he was [“virtually certain, from multiple reliable sources”](https://scottaaronson.blog/?p=10379) that AI labs were sitting on cryptography “bombshells”, while saying he was much less sure what they were. Over the following days the story grew into claims that RSA-2048 had been broken, [reported by RNZ on 1 December](https://www.rnz.co.nz/news/world/2926202/rumours-of-encryption-breakthrough-spark-alarm) as rumour, with Elon Musk saying he had heard it from a few people. Anastasia Marchenkova’s [“Eight Days of Telephone”](https://quantumfrontier.substack.com/p/eight-days-of-telephone-how-ai-proved) traces how the whole thing mutated, and her [follow-up video](https://www.youtube.com/watch?v=kWq9EZRaYmE) carries the story through the following week.

![Four rumours from 23 November to 4 December 2026, each set against what was actually there](assets/telephone-game.svg)

Four things the internet heard, and what was there. After Marchenkova’s account.

The best detail: on 30 November, the Cardano founder Charles Hoskinson and the cryptographer Nadim Kobeissi each published a cryptographic fingerprint (a SHA-256 and a SHA3-256 hash) of a forthcoming paper’s title, to prove they knew it without revealing it. A hash cannot be run backwards, but academic titles use a small vocabulary, so others had AI models generate likely titles until one matched both fingerprints, and [recovered it](https://scottaaronson.blog/?p=10405): *Quasi-polynomial quantum algorithms for integral lattices and module lattices of small rank over power-of-two cyclotomic rings*. A secret, however long, is only as safe as it is hard to guess. That title turns out to be a good map of the mathematics, and we use it below.

### The blog that lit the fuse

[Scott Aaronson’s blog](https://scottaaronson.blog/?p=10405) became the place people refreshed. Two days after the “bombshells” post, he wrote that the coming theoretical breakthrough [“will not lead to imminent danger for any currently deployed cryptosystems”](https://scottaaronson.blog/?p=10387). That travelled less far. He took a great deal of criticism for feeding the rumours, and answered it on 30 November: “My crime was basically that I refused to lie when asked directly about the subject by commenters on this blog”. He also said he regretted that working in an information void had caused him to miss key technical points.

His complaint deserves a hearing. A result shared with a circle of experts for weeks, while the public gets hints, invites exactly this. His suggestion: publish everything at once, or tell almost nobody. By 2 December he had a name for the episode, the [“quasi-cryptocalypse”](https://scottaaronson.blog/?p=10425).

### Enter the review group

On 29 November a bare new website appeared: the [Cryptography Incident Review Group](https://cirg.org/) (CIRG), 21 academic and industry cryptographers who say they aim to “review and help navigate cryptanalytic advances”, advising on how to disclose a break, tell those affected and plan for resilience. Members serve in a personal capacity and include Dan Boneh, Matthew Green, Nadia Heninger, Chris Peikert and Vinod Vaikuntanathan. An Anthropic security engineer (not a member) [shared the link](https://quantumfrontier.substack.com/p/eight-days-of-telephone-how-ai-proved) with no context, and many readers took a group for handling cryptographic breaks as proof that one had happened. It had not. Anthropic had [briefed several of its members on 16 November](https://cirg.org/statements/1/) about the lattice work, and the group published its assessment the day the paper came out.

### Then the grown-ups spoke

- **30 November:** Anthropic published its lattice papers (more below). The first thing to surface from the rumours was real mathematics with no practical effect on deployed systems.
- **2 December:** the US Office of the National Cyber Director, NSA and CISA [said](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf) AI companies had “disclosed discoveries that impact the security of some cryptography currently in use”, and assessed that these “do not present an immediate and widespread threat”. The NSA separately urged owners of US national security systems to move to post-quantum cryptography immediately. The same day, Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle [jointly urged](https://openai.com/index/joint-statement-post-quantum-cryptography/) organisations to move to NIST’s post-quantum standards as soon as possible, and Cloudflare’s chief executive, Matthew Prince, [added](https://www.nbcnews.com/tech/tech-news/tech-giants-statement-upgrade-encryption-ai-advances-anthropic-nsa-rcna612556): “Do not ignore this. Do not underestimate it.”
- **3 and 4 December:** Australia’s ASD [urged action now](https://www.cyberdaily.au/security/14537-cyber-agencies-and-big-tech-agree-the-time-for-post-quantum-cryptography-is-now), and New Zealand’s NCSC [published guidance](https://www.ncsc.govt.nz/protect-your-organisation/preparing-for-post-quantum-cryptography/).
- **3 December:** nine Bitcoin Core developers, signing as individuals, [said](https://www.coindesk.com/markets/2026/12/03/bitcoin-core-developers-promise-quantum-fix-proposals-by-end-january-2027): “We are making the availability of post-quantum signatures in Bitcoin our top priority.” They plan draft proposals by the end of January 2027: a post-quantum signature scheme, its use in Bitcoin Script and at least one new output type. “We are not aware of any concrete attacks, and have no non-public information, but feel the time to act is now,” [they wrote](https://groups.google.com/g/bitcoindev/c/5f2hUqD60ic/m/aWdUJXW2CQAJ). On 7 December one of them, Antoine Poinsot, [published a design](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338) worked out with the other signers. It is built on SHRINCS, a hash-based signature scheme whose security “rests only on SHA256”, rather than ML-DSA, because “the recent breakthrough in lattice-based cryptography” drives “some concern that particular parameters we pick today might not be considered secure in the future”. They expect other post-quantum systems may be added later. For a community that had long called quantum a distant worry, it was a sharp turn.
- **4 December:** a false rumour moved markets. It came from Martin Shkreli, still better known as “Pharma Bro”: the man who in 2015 raised the price of Daraprim, a decades-old drug for a parasitic infection that can kill people with HIV, [from US\$17.60 to US\$750 a tablet](https://www.ftc.gov/system/files/documents/cases/865_2022.01.14_opinion_and_order.pdf), was later convicted of securities fraud, and is [barred for life](https://www.npr.org/2022/01/14/1073161736/pharma-bro-martin-shkreli-barred) from the pharmaceutical industry (in October the FTC [asked a court to hold him in contempt](https://www.ftc.gov/news-events/news/press-releases/2026/10/ftc-states-ask-federal-court-hold-martin-shkreli-contempt-allegedly-violating-lifetime) for allegedly breaking that ban). Citing unverified sources, he posted that OpenAI had privately given US intelligence a proof that P = BQP. He is also, as Scott Aaronson [noted](https://scottaaronson.blog/?p=10454), a short-seller of quantum computing companies, whose valuations reportedly fell by about a billion dollars on the news. Bitcoin fell sharply, briefly below US\$42,000, about a fifth below where the day began, and 24-hour liquidations across crypto markets reached about US\$3.65 billion, [according to CoinGlass data](https://www.fxstreet.com/cryptocurrencies/news/bitcoin-drops-to-45k-as-openai-rumor-sparks-36b-liquidations-202612050111). OpenAI researchers [denied it](https://the-decoder.com/openai-denies-martin-shkrelis-unsupported-claim-of-a-pbqp-proof-that-could-threaten-rsa-and-bitcoin-encryption/) within hours. Shkreli then said he doesn’t “even know what these letters or ‘complexity classes’ mean” and had “woke up, got a phone call, and reported what \[he\] heard”. No paper, preprint or proof ever existed.
- **5 December:** OpenAI and Anthropic [jointly confirmed](https://openai.com/index/joint-statement-recent-advances-cryptography/) that they had each found weaknesses “in the underlying mathematics” of some internet cryptography. They say NIST’s post-quantum standards are not affected, the weaknesses are unrelated to the lattice papers, and they are not publishing their methods. Both are bringing their own migration forward “from several years out to the first half of 2027”.
- **6 December:** Reuters [reported, citing unnamed sources](https://www.cnbc.com/2026/12/06/nsa-ai-restrictions-cryptography.html), that the NSA is weighing restrictions on AI cryptography research and that labs had paused it.

Which cryptography? Officially, nobody has said. Several experts suspect 256-bit elliptic curves, the family behind much of today’s web security, and Bruce Schneier has written that [a reliable source told him P-256 “was broken”](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html), adding that he had no details and that to a cryptographer “broken” does not mean what it means to most people: weaker than expected, not necessarily exploitable. Treat that as unconfirmed. Bitcoin uses a different 256-bit curve, secp256k1, so a weakness in P-256 would not automatically carry over. And as Pete Shadbolt [points out](https://peteshadbolt.co.uk/writing/panic-at-the-crypto/), a classical weakness of that kind would explain the urgency even if a large quantum computer never arrives.

| What you rely on                               | Where it stood on 9 December                                                                                                  |
|------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| RSA                                            | No public break. Still falls to a large future quantum computer.                                                              |
| Elliptic curves (ECDH, ECDSA, Ed25519, X25519) | The area of most speculation. No official confirmation. Also falls to a large quantum computer. Bitcoin’s curve is not P-256. |
| ML-KEM and ML-DSA                              | Theoretical advances published against their family of mathematics. Nothing practical against the standards.                  |
| SLH-DSA (hash-based signatures), AES, SHA-2    | Nothing published that affects deployed versions.                                                                             |

### Why many cryptographers are unhappy

Marchenkova’s video captures a backlash that has been building since. Ominous warnings came with no published detail, which helped feed a market crash and left independent engineers reading an NSA inventory list to work out that 256-bit elliptic curves were the worry and ML-KEM and ML-DSA were not. Reports that the NSA asked the labs to stop uncoordinated cryptography research, and new limits on what researchers and students can explore with frontier models, alarm academics who expect cryptanalysis to be done in the open. As critics point out, keeping the findings locked away does not stop another country’s researchers, with their own AI, from finding the same mathematics.

## The part that touches post-quantum

NIST’s two main replacements, **ML-KEM** (for agreeing keys) and **ML-DSA** (for signatures), are built on **lattices**: regular grids of points, in hundreds of dimensions. You don’t need the algebra to get the idea. Three pictures show how the standards work, then we read the November paper’s title one phrase at a time. The animations loop.

### 1. The puzzle

![Animation: two pairs of arrows generate the same grid; finding the closest point is easy with short arrows and misleading with long skewed ones](assets/lattice-1-closest-point.svg)

The same grid can be described by helpful arrows or unhelpful ones. A hidden shortcut like this is the intuition behind a private key; the real ML-KEM secret is a set of small numbers.

### 2. Hiding a message (ML-KEM)

![Animation: a bit on a circular number line is masked, then unmasked with the private key and read despite a little noise](assets/lattice-2-ml-kem.svg)

ML-KEM adds deliberate noise. With the private key the noise stays small enough to ignore; without it, the result looks random.

### 3. Signing without leaking (ML-DSA)

![Animation: random points shifted by a secret; only those inside a central box are published, so the secret does not show](assets/lattice-3-ml-dsa.svg)

ML-DSA throws away any attempt that would hint at the key, and tries again. This picture is simplified: the real checks are in many dimensions.

### Reading the title, one phrase at a time

The title recovered from those fingerprints was *Quasi-polynomial quantum algorithms for integral lattices and module lattices of small rank over power-of-two cyclotomic rings*. Almost every phrase tells you something. This walk-through follows the one in [Anastasia Marchenkova’s video](https://www.youtube.com/watch?v=kWq9EZRaYmE), which we recommend; the pictures are ours.

#### Quantum

The attack needs a large, error-corrected quantum computer, which does not exist yet. It does nothing for someone with ordinary computers. That is worth saying because post-quantum cryptography runs on ordinary computers today, and two earlier candidates in NIST’s competition, SIKE and Rainbow, were broken on ordinary ones.

#### Quasi-polynomial

This is a speed class. The best known attacks on lattices are exponential: every step up in size multiplies the work. Shor’s algorithm breaks RSA because its work grows only polynomially, like n² or n³, which a big enough quantum computer can manage. Quasi-polynomial sits in between, growing like 2 raised to a power of log n. For large enough problems that is far cheaper than exponential, which is why it is a real theoretical step. Where “large enough” begins is the catch.

![Animation: exponential, polynomial and quasi-polynomial growth curves; the quasi-polynomial curve crosses below the exponential one only beyond a certain size, and larger constants push that point off the chart](assets/title-2-quasi-polynomial.svg)

Illustrative curves: 2^(0.292n) (lattice sieving), n³, and 2^((log n)²). The real constants are what make the paper “galactic”.

#### Integral lattices

A lattice is a regular grid of points, in practice with hundreds of dimensions. It is *integral* when measuring any two of its arrows against each other (their dot product) always gives a whole number; lattices built from whole-number coordinates, as in ML-KEM, are like this. Lattice cryptography rests on questions that are easy to ask and hard to answer in high dimensions: which jump between points is the shortest (the shortest vector problem), and are two grids really the same grid, turned (lattice isomorphism)?

![Animation: a grid generated by two arrows with whole-number dot products, then the question of the shortest jump, then two grids that may be rotated copies of each other](assets/title-3-integral-lattices.svg)

Easy to see in two dimensions. With 500, there are far too many jumps to check.

#### Module lattices

A completely random lattice makes keys big. [FrodoKEM](https://frodokem.org/), an unstructured design that NIST considered and did not choose, has public keys of about 10 to 22 kilobytes. Module lattices instead work with a small grid of structured blocks, which brings ML-KEM’s public key down to between 800 and 1,568 bytes. This is the “ML” in ML-KEM and ML-DSA.

![Animation: one large random grid of numbers, then a two-by-two grid of blocks, each generated from one stored row](assets/title-4-module-lattices.svg)

NIST chose compact, structured lattices in 2022 over bigger unstructured ones. This is the trade-off the paper probes.

#### Small rank

Rank is the number of blocks. ML-KEM uses 2, 3 or 4 (ML-KEM-512, -768 and -1024). ML-DSA uses grids from 4 × 4 to 8 × 7, and Falcon, being standardised as FN-DSA, uses rank 2. Small ranks are what keep keys small enough for everyday web traffic. They also matter for the attack: ML-KEM gets stronger by adding blocks of a fixed size, while the November algorithms gain as the blocks themselves grow.

![Block grids for ML-KEM (2 by 2 to 4 by 4), ML-DSA (4 by 4 to 8 by 7) and Falcon (rank 2), with public-key sizes](assets/title-5-small-rank.svg)

Public-key sizes in bytes. Each square stands for a block of 256 numbers.

#### Power-of-two

Each block holds n numbers, where n is a power of two: 256 for ML-KEM and ML-DSA, 512 or 1,024 for Falcon. That lets a chip split a multiplication in half, then in half again (the number-theoretic transform), so encryption stays fast.

![Animation: a block of 256 numbers split in half eight times down to single numbers](assets/title-6-power-of-two.svg)

About a thousand small steps instead of 65,536 multiplications.

#### Cyclotomic rings

Instead of storing or sending a 256 × 256 block of numbers, you send one row of 256. Every other row is the one above shifted one place, with the number that falls off the end wrapped round to the front and its sign flipped. Mathematically, that is arithmetic with polynomials modulo x²⁵⁶ + 1, and it shrinks each block 256-fold. The price is structure: the rows are no longer independent, and a repeating pattern is exactly what an attacker looks for. Finding hidden patterns is what quantum algorithms are good at.

![Animation: one row of eight numbers generates an eight-by-eight block, each row shifted right with the wrapped number changing sign](assets/title-7-cyclotomic-rings.svg)

Eight numbers here; 256 in ML-KEM and ML-DSA.

#### Galactic

The published paper, [*Galactic quasi-polynomial quantum algorithms for integral and module lattices*](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf), added one word, with admirable candour. “Galactic” is mathematicians’ slang for an algorithm that only wins at sizes far beyond anything anyone will use. At n = 256, a quasi-polynomial cost could be anything from about 2⁶⁴ steps, which would be alarming, to past 2³⁰⁰, which is hopeless, depending on the exponent and hidden constants. The paper and its companion work give concrete bounds, and the authors say the algorithms “are not practical for the parameter sets of ML-KEM and ML-DSA”.

![A doubling scale from 2 to the 0 to 2 to the 1000, marking the SHA-1 collision, a year of Bitcoin mining, the best known attack on ML-KEM-512, the atoms in the observable universe, 2 to the 300, and the November attack](assets/galactic-scale.svg)

Each step up doubles the number, so equal spacing hides enormous gaps.

*The live article has an interactive calculator here: slide the exponent c in 2^((log₂ 256)^(c)) and watch the cost go from 2⁶⁴ (c = 2) past 2³⁰⁰ (c ≈ 2.75) to 2¹⁰⁰⁰ (c ≈ 3.33).*

### Why it does not threaten the standards

The [review group’s assessment](https://cirg.org/statements/1/) agrees with the authors, and adds the scale: even 2¹⁰⁰⁰ quantum operations (a number about 300 digits long) would fall far short of what the attack needs against the smallest versions. It also notes the mismatch in the picture below: the speed-up applies as the structured pieces grow, while ML-KEM and ML-DSA get stronger by using more pieces of a fixed size. The UK’s NCSC says the work [does not threaten the deployed standards](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research).

![ML-KEM adds security by using more blocks of 256 numbers; the November attack gains as the blocks themselves get bigger](assets/attack-knobs.svg)

Two different knobs. From the CIRG assessment.

Quantum lattice scares have turned on fine print before. In 2016, Ronald Cramer, Léo Ducas, Chris Peikert and Oded Regev [found a quantum algorithm](https://eprint.iacr.org/2015/313) for *ideal* lattices over the same power-of-two rings; it was real, but its approximation was too loose to touch Ring-LWE or Kyber, the forerunner of ML-KEM. In April 2024, Yilei Chen [posted a quantum algorithm](https://eprint.iacr.org/2024/555) that would have reached all lattices, even unstructured ones; a bug was found within days and the claim withdrawn. This time the proof is machine-checked and the experts accept it. What holds it back is the constants.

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
- **The government strategy** already names the risk. The [Cyber Security Strategy for 2026 to 2030](https://www.dpmc.govt.nz/sites/default/files/2026-02/nz-cyber-security-strategy-2026-30.pdf) warns quantum computing could turn “today’s secure communications into tomorrow’s open books”, and the [action plan](https://www.dpmc.govt.nz/sites/default/files/2026-02/nz-cyber-security-action-plan-2026-27.pdf) gives the NCSC a task on quantum-resistant cryptographic material.
- **The critical infrastructure proposals** published alongside them [do not mention cryptography](https://www.dpmc.govt.nz/sites/default/files/2026-03/nz-cyber-security-discussion-doc-feb-2026-v2.pdf). We [said so in our submission](https://kaysec.spinsphere.xyz/we-submitted-to-the-dpmc-critical-infrastructure-consultation-heres-what-we-said/), and nothing since has changed our view.
- **Readiness was already a concern.** In May, [RNZ reported](https://www.rnz.co.nz/news/political/594378/government-told-to-prepare-for-quantum-computers-able-to-break-encryption) a 2025 government security report finding agencies were not giving cyber security and emerging technology enough time or money, and the NCSC saying it was widening the approved algorithm list to include post-quantum ones.
- **There is still [no New Zealand deadline](https://kaysec.spinsphere.xyz/does-new-zealand-have-a-post-quantum-deadline/).** [NZISM section 2.4](https://kaysec.spinsphere.xyz/what-is-nzism-2-4/) asks agencies to prepare. Australia is aiming at 2030, the UK wants high-priority systems migrated by 2031, and [NIST’s final roadmap](https://kaysec.spinsphere.xyz/nist-ir-8547-is-final-2030-is-now-a-date-not-a-mood/) deprecates RSA and elliptic curves after 2030. Germany’s financial regulator now [expects a migration roadmap by mid-2027](https://quantumzeitgeist.com/bafin-banks-need-action-cryptography/) from the firms it supervises.

The sensible reading of “no urgent action” is *do not panic-replace things*. It is not *do nothing*. The work that takes years (finding your cryptography) is the same whether the next surprise is quantum, mathematical or a browser deadline. We [argued last month](https://kaysec.spinsphere.xyz/stop-counting-qubits-start-counting-board-meetings/) for counting board meetings rather than qubits. There are now fewer comfortable ones left: Bitcoin’s developers, OpenAI and Anthropic have all given themselves 2027 dates.

### What our December rescan found

On 8 December we rescanned the same 118 critical infrastructure targets as in [June](https://kaysec.spinsphere.xyz/seven-weeks-later-nz-critical-infrastructure-pqc-the-june-2026-update/), with the same scanner. Three could not be scanned, the same three as in June: one energy target fails the handshake on its bare domain (its www site works), and two health domains appear to be retired. Percentages are of the 115 that answered, in June as now. **PQC** below means one thing: the server completed a hybrid key exchange (`X25519MLKEM768`, classical and post-quantum together). That protects recorded traffic against [harvest now, decrypt later](../2026-08-06-quantum-springtime-harvest-now-decrypt-later/README.md). It says nothing about certificates, internal systems or stored data.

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

One TLS handshake to port 443 of one primary domain per organisation, from one location, on one day. It says nothing about systems behind the front door. CDN detection reads web server headers and misses some providers. The certificate and browser-like measurements are new in December. Code and sector-level results are on [GitHub](https://github.com/spinsphere/nzism-pqc-audit). The news picture was checked on 9 December 2026 and is changing daily; claims about unpublished findings cannot be independently verified. Events added on 10 December are sourced to the statements and reports linked in the text, apart from the cryptographers’ backlash, which is as described in Marchenkova’s video.

## References

1.  ONCD, NSA and CISA. Joint statement on recent advances in cryptographic and cybersecurity capabilities, 2 December 2026. [https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf)
2.  OpenAI and Anthropic. Joint statement on recent advances in cryptography, 5 December 2026. [https://openai.com/index/joint-statement-recent-advances-cryptography/](https://openai.com/index/joint-statement-recent-advances-cryptography/)
3.  Anthropic. Galactic quasi-polynomial quantum algorithms for integral and module lattices, November 2026. [https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf)
4.  Cryptography Incident Review Group. Initial assessment of Anthropic’s findings on lattice cryptography, 30 November 2026. [https://cirg.org/statements/1/](https://cirg.org/statements/1/)
5.  UK NCSC. Statement on recent post-quantum cryptography research, 1 December 2026. [https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)
6.  NCSC New Zealand. Preparing for post-quantum cryptography (guidance), 4 December 2026. [https://www.ncsc.govt.nz/protect-your-organisation/preparing-for-post-quantum-cryptography/](https://www.ncsc.govt.nz/protect-your-organisation/preparing-for-post-quantum-cryptography/)
7.  NCSC New Zealand. Preparing for post-quantum cryptography (news), 4 December 2026. [https://www.ncsc.govt.nz/news/preparing-for-post-quantum-cryptography/](https://www.ncsc.govt.nz/news/preparing-for-post-quantum-cryptography/)
8.  DPMC. New Zealand’s Cyber Security Strategy, 2026 to 2030, February 2026. [https://www.dpmc.govt.nz/sites/default/files/2026-02/nz-cyber-security-strategy-2026-30.pdf](https://www.dpmc.govt.nz/sites/default/files/2026-02/nz-cyber-security-strategy-2026-30.pdf)
9.  Chrome Root Program. Chrome will soon block certificate chains that include P-256 CA keys, December 2026. [https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o)
10. Scott Aaronson. Shtetl-Optimized, 25 November 2026. [https://scottaaronson.blog/?p=10379](https://scottaaronson.blog/?p=10379)
11. Scott Aaronson. Now it can be told, Shtetl-Optimized, 30 November 2026. [https://scottaaronson.blog/?p=10405](https://scottaaronson.blog/?p=10405)
12. Scott Aaronson. Shtetl-Optimized, 27 November 2026. [https://scottaaronson.blog/?p=10387](https://scottaaronson.blog/?p=10387)
13. Scott Aaronson. Two podcasts about the quasi-cryptocalypse, 2 December 2026. [https://scottaaronson.blog/?p=10425](https://scottaaronson.blog/?p=10425)
14. Cryptography Incident Review Group. Home page and members, accessed 9 December 2026. [https://cirg.org/](https://cirg.org/)
15. Scientific American. Anthropic mathematician proves Riemann hypothesis, 20 November 2026. [https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/](https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/)
16. Simon McCorkindale. Quantum Springtime: harvest now, decrypt later. Kaysec, 6 August 2026. [https://kaysec.spinsphere.xyz/quantum-springtime-harvest-now-decrypt-later-a-look-into-how-whos-actually-farming-your-encrypted-data/](../2026-08-06-quantum-springtime-harvest-now-decrypt-later/README.md)
17. Anastasia Marchenkova. Eight days of telephone, 30 November 2026. [https://quantumfrontier.substack.com/p/eight-days-of-telephone-how-ai-proved](https://quantumfrontier.substack.com/p/eight-days-of-telephone-how-ai-proved)
18. Anastasia Marchenkova. The truth about Anthropic “breaking encryption”: is quantum dead? Video, YouTube, December 2026. [https://www.youtube.com/watch?v=kWq9EZRaYmE](https://www.youtube.com/watch?v=kWq9EZRaYmE)
19. Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle. Joint statement on transition to post-quantum cryptography, 2 December 2026. [https://openai.com/index/joint-statement-post-quantum-cryptography/](https://openai.com/index/joint-statement-post-quantum-cryptography/)
20. CoinDesk. Bitcoin Core developers promise quantum fix proposals by end of January 2027, 3 December 2026. [https://www.coindesk.com/markets/2026/12/03/bitcoin-core-developers-promise-quantum-fix-proposals-by-end-january-2027](https://www.coindesk.com/markets/2026/12/03/bitcoin-core-developers-promise-quantum-fix-proposals-by-end-january-2027)
21. Antoine Poinsot, Cory Fields, Greg Sanders, Jonas Nick, Matt Corallo, Michael Ford, Murch, Pieter Wuille and Tim Ruffing. Joint statement on post-quantum signature prioritization, bitcoindev mailing list, December 2026. [https://groups.google.com/g/bitcoindev/c/5f2hUqD60ic/m/aWdUJXW2CQAJ](https://groups.google.com/g/bitcoindev/c/5f2hUqD60ic/m/aWdUJXW2CQAJ)
22. Antoine Poinsot. Design for a Bitcoin cryptography upgrade, Delving Bitcoin, 7 December 2026. [https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)
23. Scott Aaronson. BQP lives another day!, Shtetl-Optimized, 5 December 2026. [https://scottaaronson.blog/?p=10454](https://scottaaronson.blog/?p=10454)
24. US District Court, Southern District of New York. FTC v. Vyera Pharmaceuticals and Shkreli, opinion and order, 14 January 2022. [https://www.ftc.gov/system/files/documents/cases/865_2022.01.14_opinion_and_order.pdf](https://www.ftc.gov/system/files/documents/cases/865_2022.01.14_opinion_and_order.pdf)
25. US Federal Trade Commission. FTC, states ask federal court to hold Martin Shkreli in contempt for allegedly violating lifetime ban, October 2026. [https://www.ftc.gov/news-events/news/press-releases/2026/10/ftc-states-ask-federal-court-hold-martin-shkreli-contempt-allegedly-violating-lifetime](https://www.ftc.gov/news-events/news/press-releases/2026/10/ftc-states-ask-federal-court-hold-martin-shkreli-contempt-allegedly-violating-lifetime)
26. NPR. ‘Pharma Bro’ Martin Shkreli is ordered to return \$64M, barred from drug industry, 14 January 2022. [https://www.npr.org/2022/01/14/1073161736/pharma-bro-martin-shkreli-barred](https://www.npr.org/2022/01/14/1073161736/pharma-bro-martin-shkreli-barred)
27. Ronald Cramer, Léo Ducas, Chris Peikert and Oded Regev. Recovering short generators of principal ideals in cyclotomic rings, Eurocrypt 2016. [https://eprint.iacr.org/2015/313](https://eprint.iacr.org/2015/313)
28. Yilei Chen. Quantum algorithms for lattice problems, April 2024 (withdrawn claim). [https://eprint.iacr.org/2024/555](https://eprint.iacr.org/2024/555)
29. Pete Shadbolt. Panic! at the crypto, 6 December 2026. [https://peteshadbolt.co.uk/writing/panic-at-the-crypto/](https://peteshadbolt.co.uk/writing/panic-at-the-crypto/)
30. Md. Sultanul Arifin and co-author. Who chooses post-quantum? Hybrid key exchange on inbound SMTP, arXiv preprint, December 2026. [https://arxiv.org/abs/2612.10319](https://arxiv.org/abs/2612.10319)
31. Anthropic. formal-math repository (Lean proofs), accessed 9 December 2026. [https://github.com/anthropics/formal-math](https://github.com/anthropics/formal-math)
32. Anthropic. VP vs VNP: notes and proof, November 2026. [https://github.com/anthropics/formal-math/tree/main/vp-vnp](https://github.com/anthropics/formal-math/tree/main/vp-vnp)
33. OpenAI. Mathematics results log (history.md), accessed 9 December 2026. [https://github.com/openai/math/blob/main/history.md](https://github.com/openai/math/blob/main/history.md)
34. RNZ. Rumours of encryption breakthrough spark alarm, 1 December 2026. [https://www.rnz.co.nz/news/world/2926202/rumours-of-encryption-breakthrough-spark-alarm](https://www.rnz.co.nz/news/world/2926202/rumours-of-encryption-breakthrough-spark-alarm)
35. NBC News. Tech giants issue urgent call to advance encryption over AI advances, 3 December 2026. [https://www.nbcnews.com/tech/tech-news/tech-giants-statement-upgrade-encryption-ai-advances-anthropic-nsa-rcna612556](https://www.nbcnews.com/tech/tech-news/tech-giants-statement-upgrade-encryption-ai-advances-anthropic-nsa-rcna612556)
36. Bruce Schneier. NSA urging rapid transition to post-quantum cryptography, Schneier on Security, 3 December 2026. [https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html)
37. Cyber Daily. Cyber agencies and big tech agree: the time for post-quantum cryptography is now, 4 December 2026. [https://www.cyberdaily.au/security/14537-cyber-agencies-and-big-tech-agree-the-time-for-post-quantum-cryptography-is-now](https://www.cyberdaily.au/security/14537-cyber-agencies-and-big-tech-agree-the-time-for-post-quantum-cryptography-is-now)
38. FXStreet. Why is crypto falling today? (CoinGlass liquidation data), 5 December 2026. [https://www.fxstreet.com/cryptocurrencies/news/bitcoin-drops-to-45k-as-openai-rumor-sparks-36b-liquidations-202612050111](https://www.fxstreet.com/cryptocurrencies/news/bitcoin-drops-to-45k-as-openai-rumor-sparks-36b-liquidations-202612050111)
39. The Decoder. OpenAI denies Martin Shkreli’s unsupported claim of a P=BQP proof, 5 December 2026. [https://the-decoder.com/openai-denies-martin-shkrelis-unsupported-claim-of-a-pbqp-proof-that-could-threaten-rsa-and-bitcoin-encryption/](https://the-decoder.com/openai-denies-martin-shkrelis-unsupported-claim-of-a-pbqp-proof-that-could-threaten-rsa-and-bitcoin-encryption/)
40. CNBC (Reuters). NSA is weighing restrictions on AI-powered cryptography work, 6 December 2026. [https://www.cnbc.com/2026/12/06/nsa-ai-restrictions-cryptography.html](https://www.cnbc.com/2026/12/06/nsa-ai-restrictions-cryptography.html)
41. Reseller News. NCSC NZ doubles down on post-quantum cryptography transition, 7 December 2026. [https://www.reseller.co.nz/article/4257106/ncsc-nz-doubles-down-on-post-quantum-cryptography-transition.html](https://www.reseller.co.nz/article/4257106/ncsc-nz-doubles-down-on-post-quantum-cryptography-transition.html)
42. DPMC. New Zealand’s Cyber Security Action Plan, 2026 to 2027, February 2026. [https://www.dpmc.govt.nz/sites/default/files/2026-02/nz-cyber-security-action-plan-2026-27.pdf](https://www.dpmc.govt.nz/sites/default/files/2026-02/nz-cyber-security-action-plan-2026-27.pdf)
43. DPMC. Strengthening the cyber resilience of New Zealand’s critical infrastructure (discussion document), February 2026. [https://www.dpmc.govt.nz/sites/default/files/2026-03/nz-cyber-security-discussion-doc-feb-2026-v2.pdf](https://www.dpmc.govt.nz/sites/default/files/2026-03/nz-cyber-security-discussion-doc-feb-2026-v2.pdf)
44. RNZ. Government told to prepare for quantum computers able to break encryption, 6 May 2026. [https://www.rnz.co.nz/news/political/594378/government-told-to-prepare-for-quantum-computers-able-to-break-encryption](https://www.rnz.co.nz/news/political/594378/government-told-to-prepare-for-quantum-computers-able-to-break-encryption)
45. Quantum Zeitgeist. Banks lead UK firms in adopting post-quantum key exchange (DuoKey scan), 27 November 2026. [https://quantumzeitgeist.com/cdn-providers-post-quantum-key-exchange/](https://quantumzeitgeist.com/cdn-providers-post-quantum-key-exchange/)
46. Quantum Zeitgeist. BaFin finds banks need action on cryptography, 8 December 2026. [https://quantumzeitgeist.com/bafin-banks-need-action-cryptography/](https://quantumzeitgeist.com/bafin-banks-need-action-cryptography/)
47. FrodoKEM. Project site (parameters and key sizes). [https://frodokem.org/](https://frodokem.org/)
48. Kaysec. nzism-pqc-audit: scanner, target list and sector-level results. [https://github.com/spinsphere/nzism-pqc-audit](https://github.com/spinsphere/nzism-pqc-audit)

*Kaysec is the post-quantum security practice of [Spinsphere](https://spinsphere.xyz/), a New Zealand-based quantum technology company. We help NZ organisations with cryptographic inventory, HNDL risk assessment, TLS configuration auditing, and PQC migration planning. [Get in touch](https://spinsphere.xyz/contact).*

*Claude, made by Anthropic, was used to assist the research, visuals and writing of this article. Anthropic is one of the companies this article reports on.*

***If it lives long, protect it.***

*An [archived copy of this article](https://github.com/spinsphere/nzism-pqc-audit/blob/main/articles/2026-12-08-nothing-is-broken-yet-move-anyway/README.md), with its figures, is kept on GitHub alongside the scan data, so it stays available if this site is not.*

See the [readiness snapshot](https://kaysec.spinsphere.xyz/#theme-services), or run the [free external posture check](https://kaysec.spinsphere.xyz/welcome/).
