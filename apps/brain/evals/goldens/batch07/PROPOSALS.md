# Batch 7 — per-segment proposals (NOTHING LOCKED, NOTHING RULED)

**Status, 2026-12-08:** draw persisted, queues walked to the ceiling of **13 positions**, every
walked segment given a **proposed** disposition. **No item is locked, no exclusion is logged, no
§10.1 row is opened, and no guideline text changed.** Every disposition below is the annotator's
proposal for the reviewer's per-segment ruling, exactly as batch 6 presented each segment before
its lock. Batch 6 never committed an unlocked item. These drafts are deliberately kept in this
markdown file rather than in `items/` or `segments/`, because several scripts and tests glob
`batch0*/items/*.json` as gold (`evals/recordings/batch0506/verify_recording.py:70`, the
`holdout/audit`, `holdout/splitting` and `holdout/accept_sets` scripts). A draft placed there
would be counted as gold before it is ruled.

## The draw

- **Command:**
  `uv run python evals/corpus.py draw --seed 8122026 --count 10 --hard 5 --write evals/goldens/batch07/draw.json`
  (run from `apps/brain`).
- **The seed:** the reviewer gave `08122026`. `--seed` is `type=int`, so it was passed as
  `8122026`, the same stripping batch 6 recorded for `06102026`.
- **Pool:** 1,547 segments, 408 hard and 1,139 standard. Stratum is `xref_pct ≥ 20` from
  `corpus_manifest.json`, read by `build_pool()`.
- **The split:** 5 hard + 5 standard, declared before the draw. With `--overdraw 5` the tool emits
  25-segment ordered queues per stratum.
- **Reproducibility:** two scratch runs and the committed run are byte-identical (sha256
  `5bc9a3a1…cd5f5f8`). As a known-answer check on the tool, re-running batch 6's own arguments
  (`--seed 06102026 --count 10 --hard 4`) reproduces the committed `batch06/draw.json`
  byte-identically.
- **Exclusion rule, as batch 6 applied it:** a queue position whose segment already appears in any
  earlier batch (an item, a segment record or an exclusion) is **skipped and not counted as
  walked**. Batch 6 did this with `C04-117` at hard position 4. In this draw, hard position 8
  (`C04-174`: batch 1 exclusion, batch 5 item) and hard position 10 (`C04-150`: batch 3 exclusion)
  are pre-used. Neither is reached by the walk below, and no walked position is pre-used or appears
  in any holdout file.

## The walk and the budget

Batch 6's close-out measured **0.75 items per position** in both strata. A ten-item draw therefore
costs about **13 positions**, which is the ceiling here. The walk takes the hard queue first until
its target is met, then the standard queue, as batch 6 did.

| stratum | positions walked | proposed items | proposed exclusions |
| :--- | --: | --: | --: |
| hard | 7 (1–7) | 5 (`C04-055` 1, `C04-063` 3, `C20-005` 1) | 4 (`C04-098`, `E03-052`, `C04-047`, `E01-001`) |
| standard | 6 (1–6) | 5 (`C14-040` 1, `C14-080` 2, `C05-032` 1, `C06-018` 1) | 2 (`C11-024`, `C05-053`) |
| **total** | **13** | **10** | **6** |

**The projection reaches 10 items at exactly 13 positions only if every recommendation below is
ruled as proposed.** Several rulings move the count:
- `C04-063`'s S4 counted gives 3 → 0 items (band).
- `C14-080` at 1 item, or excluded, gives 2 → 1 or 0.
- `C06-018` excluded under §2.5 gives 1 → 0.

Any downward ruling leaves the batch short. **Per batch 6's close-out precedent, a shortfall is
recorded rather than walked off**: walking position 14 or beyond would exceed the 13-position
ceiling and needs a reviewer decision.

**Live model calls: zero.** Batch 6 made none during annotation; its cassettes came from the
separately approved batches 5–6 recording pass (2026-10-09). The same applies here.

**Escalations: 2 of 2 used.** These are rule-level questions the guideline itself leaves open:
`E03-052` (F38's undecided main-predicate question) and `C14-080` (F39's warranting-stem class).
Every other question is a ruling proposal under an existing rule.

---

## HARD QUEUE

### Hard 1 — `C04-098` (C04, 1,910 chars) — PROPOSE: EXCLUDE WHOLE on §2's 1–3 band

Candidate obligation-bearing clauses:
- **S1:** *"Miltenyi shall determine, at its option and expense, to establish … back-up
  manufacturing facilities"*. A `shall`-shaped discretion clause (`at its option`), §2.5.1's reach.
- **S2a:** *"Use of a Secondary Location must be notified to Bellicum in writing"*. An agentless
  passive, §3.5.3.
- **S2b:** *"Miltenyi shall use its best efforts to provide to Bellicum … samples"*.
- **S3:** *"it shall provide reasonable prior written notice thereof (not less than [page header]
  six (6) months in advance) to Bellicum"*. The C04 page header splices the temporal, §8.7.
- **S4:** *"Miltenyi shall have sole responsibility for all activities in connection with the
  setup and approval of the Secondary Location"*. An active-verb allocation (`have`), so it is
  outside §8.8.4's copular precondition.

Even setting S1 aside under §2.5.1 and folding S2a into S3 as a restatement (§4.3.1), **S2b, S3 and
S4 remain, plus S2a if it is not a restatement: 3 or 4 clauses.**

**Options**
- **(A) Exclude whole on the band (4 clauses).** S2a and S3 are two different notices: S2a is that
  a Secondary Location is in *use*, S3 is a *decision to qualify* one, six months ahead. Precedent:
  `C14-030`.
- **(B) Annotate 3 items** (S2b, S3, S4), reading S2a as a restatement of S3 and S1 as §2.5.1
  discretion.

**Recommend (A).** The two notices have different triggers and different timing, so §4.3.1's
restatement test is not met.

### Hard 2 — `E03-052` (E03, 873 chars) — PROPOSE: EXCLUDE WHOLE at zero clauses — **ESCALATION 1 of 2**

- **S1** is a heading.
- **S2a:** *"Any notice … must be in writing and delivered …"*. A notice subject, so §3.5 gives no party
  slot. This is F38's measured notice-subject class.
- **S2b:** *"Notice shall be deemed sufficiently given … upon the earliest of …"*. A deeming fiction,
  not obligation-bearing (§2.6's `shall be deemed` class).
- **The only candidate** is the embedded relative clause *"at any address such Party may designate
  by prior written notice to the other in accordance with this Section 11.3"* [334:447].

**F38 named this exact segment and left the question open in terms:** *"whether that embedded clause
is itself annotatable is §3.2's main-predicate question and is not decided here."*

**Options**
- **(A) Exclude at zero.** An embedded `may` inside an address-designation relative clause is not
  the sentence's main predicate. It modifies the address noun phrase of a notice-subject duty.
- **(B) Annotate 1 `MAY` item.** Obligor `such Party`, obligee `the other`, action
  `NOTIFY`-adjacent or off-taxonomy (`designate`). This would be the corpus's first item drawn from
  a non-main-predicate clause.
- **(C) Rule the main-predicate question generally** as a §10 amendment, with this segment as the
  motivating case.

**Recommend (A).** I also flag (C) as the general question, since F38 already measured the class at
8 raw / 6 adjudicated notice-subject segments.

### Hard 3 — `C04-055` (C04, 377 chars) — PROPOSE: ANNOTATE 1 ITEM

- **S1** is a heading.
- **S2** [25:377]: *"Subject to responsibilities pertaining to Bellicum Product(s) that are solely reserved by
  Bellicum under this Agreement, and subject to the provisions in this Article 4 (including Section
  4.7), Miltenyi will be solely responsible for all regulatory activities with respect to any
  Miltenyi Product, including the manufacture and quality control thereof."*
- **§8.8.4:** copular `be responsible for` X. The complement head is `regulatory activities`, a
  functional domain the obligor must run, so it is **RENDER and obligation-bearing**.

Proposed fields:
- **modality:** `MUST`.
- **obligor:** `Miltenyi`. **obligee:** `ABSENT` (§3.5; Bellicum appears only inside the condition).
- **conditions:** the two `subject to` phrases, quoted verbatim (§3.8.1 branch 2; `C10-01`'s
  self-reference precedent). The cross-reference to `Section 4.7` sits inside a verbatim condition
  quote, so §2's scored-field test does not exclude.
- **temporal:** `null`.

**Open — action.**
- **(A)** `ENSURE`.
- **(B)** `PROCESS` + `action_not_in_taxonomy`, on `C06-02`'s locked *"Merchant shall be … solely
  responsible for the disposition"* precedent.

**Recommend (B),** for consistency with `C06-02`.

### Hard 4 — `C04-047` (C04, 1,922 chars) — PROPOSE: EXCLUDE WHOLE on the band

The C04 page header splices S2. The F27 splitter guard fires at S6/S7 (`[...***...]`), so those two
fragments are one sentence.

Candidate clauses:
- **S2:** *"Bellicum shall notify Miltenyi thereof in writing"*.
- **S4:** *"Miltenyi may withhold its consent … if Miltenyi reasonably determines …"*. A restricted
  `MAY` with a stated standard.
- **S5:** *"a technical and cost review which shall be conducted … by Miltenyi"*.
- **S6/S7:** *"Miltenyi shall use [...***...] to implement the proposed Bellicum-Requested Change"*.

S3 (*"shall be subject to Miltenyi's consent"*) and S8 (*"For clarity …"*) are status, not duties.

**At least 4 clauses on any reading. Recommend: exclude whole on the band.** No real alternative
reading reaches 3.

### Hard 5 — `C04-063` (C04, 1,213 chars) — PROPOSE: ANNOTATE 3 ITEMS

- **Item 1** [47:815]:
  - modality `MUST`, action `NOTIFY`;
  - obligor `Each Party`, obligee `the other Party`;
  - temporal `null`, with `promptly` as a vague temporal phrase (§15.1);
  - `mutual_obligation` (§8.4 / §8.4.2).
- **Item 2** [816:1004]:
  - modality `MUST`, action `DELIVER` (accept set `PROVIDE`);
  - obligor `Each Party`, obligee `the other Party`;
  - `as soon as practicable after any contact with or receipt of any Communication` is a vague
    lead-time phrase (§15.1; check §8.11);
  - `mutual_obligation`.
- **Item 3** [1141:1213]: *"Each Party shall obligate its Affiliates and Subcontractors
  accordingly."*
  - modality `MUST`, action `ENSURE` (accept set `PROCURE`);
  - obligor `Each Party`, obligee `ABSENT`.
  - This is a §4.3.2 flow-down. `accordingly` is in-segment anaphora (§3.8.4), so it is
    self-contained at sentence granularity.

**Open — S4** [1005:1140], *"Each Party reserves the right to redact its Confidential Information
… from such Communications."*

**Options**
- **(A)** Not counted. It is a right scoped to a party's own information with no correlative duty
  (§2's right-only row read through §2.5). The segment carries **3 items**.
- **(B)** Counted as an annotatable restricted `MAY`. That makes **4 clauses** and excludes the
  segment whole on the band.

**Recommend (A).**

### Hard 6 — `E01-001` (E01, 280 chars) — PROPOSE: EXCLUDE WHOLE (recital)

*"… WHEREAS, each of TWX and Time desires to reflect …"*. A recital, §2's first exclusion row. The
`will provide` clause belongs to the recital's narrative of the parties' purposes, not to an
operative undertaking.

**Recommend: exclude.** The only counter-reading would treat a recital as operative, and nothing in
the guideline supports that.

### Hard 7 — `C20-005` (C20, 236 chars) — PROPOSE: ANNOTATE 1 ITEM

Span [3:236]: *"For the first sixty (60) minutes of Downtime during Normal Business Hours or the first four (4)
hours of Downtime outside of Normal Business Hours ("Initial Downtime"), eGain will credit
Customer's account for one (1) day of service."*

Proposed fields:
- **modality:** `MUST`.
- **obligor:** `eGain`. **obligee:** `Customer` (the possessive on `account` names the party owed
  the credit; check §3.5).
- **conditions:** the Downtime phrase, as the triggering circumstance.
- **temporal:** `null`.

**Open — action.** There is no `CREDIT` in the 34-verb `ACTIONS`.
- **(A)** `PAY` (accept set `REIMBURSE`), reading a service credit as a payment in kind.
- **(B)** `action_not_in_taxonomy` (§8.8), because a credit is an accounting offset, not a payment.

**Recommend (B).** It is the conservative reading.

**Hard target met at position 7** (5 proposed items). Positions 8 (`C04-174`) and 10 (`C04-150`)
would be skipped as pre-used, but they are not reached.

---

## STANDARD QUEUE

### Standard 1 — `C11-024` (C11, 548 chars) — PROPOSE: EXCLUDE WHOLE on the band

Candidate clauses:
- **S2a:** *"Only such … materials … as are authorized by BKC … shall be used, sold, or distributed"*. An
  agentless passive.
- **S2b:** *"no display or use of the Burger King Marks shall be made without the prior written
  permission of BKC"*. An agentless `MUST_NOT`.
- **S3:** *"All materials … shall bear such notice … as BKC may specify"*. A thing subject; `C04-03`
  and `C14-05` show a thing subject does not by itself exclude.
- **S4:** *"The Franchisee agrees to comply with the advertising and promotional standards"*.

That is 4 clauses.

**Options**
- **(A) Exclude on the band.**
- **(B) Annotate 3 items,** reading S2a and S2b as one compound restriction.

**Recommend (A).** S2a and S2b govern different objects (materials, and the Marks) under different
permissions.

### Standard 2 — `C14-040` (C14, 349 chars) — PROPOSE: ANNOTATE 1 ITEM

Span [0:284]: *"NICE will purchase from Contractor inventory of Permitted Components not required … (hereinafter:
the "FIRST QUARTER") as detailed below."*

Proposed fields:
- **modality:** `MUST`.
- **action:** `PROCURE` (§8.8.3: `purchase` is mappable to `PROCURE`).
- **obligor:** `NICE`. **obligee:** `Contractor`.
- **object_class:** `inventory`.
- **temporal:** `null`.

S2 (*"The following terms shall have the definitions …"*) is a definition lead-in, not
obligation-bearing.

**Open — §2's cross-reference test.** `as detailed below` appears twice and points to text outside
the segment.
- **(A)** Not excluding. No scored field needs it: the action, both parties and the object class are
  all determinable in-segment.
- **(B)** Exclude, if the reviewer reads *which* inventory as part of the object's scored value.

**Recommend (A).** `object_class` is a class, not an instance.

### Standard 3 — `C14-080` (C14, 788 chars) — PROPOSE: ANNOTATE 2 ITEMS — **ESCALATION 2 of 2**

- **Item 1** [23:321]: *"Contractor warrants to NICE that each of the Products … will have been manufactured, configured
  and tested in conformance with the Specifications … and be free from defects … for the Warranty
  Period."* This is the warranting stem itself, not an orphan.
- **Item 2** [705:749]: *"and Contractor shall notify NICE accordingly"*. A parenthetical duty: modality `MUST`, action
  `NOTIFY`, obligor `Contractor`, obligee `NICE`. It is conditioned on *"if Contractor cannot
  obtain warranty service for same from the supplier"*.
- **Not obligation-bearing:** *"for which NICE shall be responsible"*. Copular `be responsible
  for`, with the defect or malfunction as complement, which is **ABSORB** under §8.8.4 (another's
  fault or risk).

**No warranty has ever been locked**; no item's span contains `warrants`. F39 explicitly opens
*"the 22-segment / 9-document warranting-stem class generally"*, so Item 1's disposition is F39's
question.

**Options for Item 1**
- **(A)** Annotate it: `MUST`, `REPRESENT`, obligor `Contractor`, obligee `NICE`, temporal `DURING`
  `the Warranty Period`. The segment then carries **2 items**.
- **(B)** Not obligation-bearing: a present-tense warranty takes effect at execution, §3.2.1's
  reasoning. The segment then carries **1 item**.
- **(C)** Hold the segment until F39 is ruled.

**Recommend (C).** If the reviewer prefers to rule now, I recommend (A) over (B), because a quality
warranty with a duration is monitorable in a way a `hereby` grant is not. I do not make that call.

### Standard 4 — `C05-032` (C05, 315 chars) — PROPOSE: ANNOTATE 1 ITEM

Span [27:315]: *"Biocept will be responsible for the logistics associated with its own marketing efforts and
performance of the Technical Component of the Assay, including distribution of shipping materials
and sample collection systems by its sales representatives, patient referral and customer
service."*

- **§8.8.4:** the complement head is `logistics`, a functional domain the obligor must run, so it is
  **RENDER**.
- **Proposed fields:** modality `MUST`; obligor `Biocept`; obligee `ABSENT`; temporal `null`.

**Open — action.** Same choice as `C04-055`.
- **(A)** `ENSURE`.
- **(B)** `PROCESS` + `action_not_in_taxonomy`.

**Recommend (B)**, for the same consistency reason.

### Standard 5 — `C06-018` (C06, 274 chars) — PROPOSE: ANNOTATE 1 `MAY` ITEM

Span [59:273]: *"Purchaser shall have the right, upon written notice to Merchant and as reflected in notices
filed in the Bankruptcy Cases from time to time, direct Merchant to reject any Lease or Contract as
specified by Purchaser"*.

Proposed fields:
- **modality:** `MAY` (§3.2: `shall have the right`). `C13-03` is the locked precedent.
- **obligor:** `Purchaser`. **obligee:** `Merchant`.
- **conditions:** `upon written notice to Merchant …`.

**Open — two questions.**
- **(1) §2.5:** is this a restricted right with monitorable stakes? It is conditioned on notice and
  binds Merchant to act, so I propose *restricted*.
- **(2) action:** there is no `DIRECT` member.
  - **(A)** `TERMINATE` (accept set; rejecting an executory contract ends it).
  - **(B)** `action_not_in_taxonomy`.

**Recommend (B).** The obligor's act is *directing*; the rejection is Merchant's act.

The lead-in *"(xx) in addition to the Lease/Contract Designation Rights"* is context-setting and sits
outside the span, so it is not a scored-field dependence.

### Standard 6 — `C05-053` (C05, 1,946 chars) — PROPOSE: EXCLUDE WHOLE at zero clauses

- **S2:** `may conceive` states a possibility, not a permission.
- **S3–S5:** `will be determined` / `will be owned` state future facts about the agreement (§3.2's
  `will` rule).
- **S6–S7:** `hereby grants` licences are §3.2.1 self-executing performatives.

**Recommend: exclude.** No reading yields an obligation-bearing clause.

**Standard projection: 5 items at position 6, under the recommendations above (with `C14-080` at
2).**

---

## Rows that would be opened (proposed, NOT opened — each carries `OPENED BY`)

- **F43 (proposed), `OPENED BY E03-052`:** §3.2's main-predicate question for an embedded `may` in a
  relative clause. Only if the reviewer chooses `E03-052` option (C).
- **No row for `C14-080`:** it falls under the existing **F39**, which would gain this segment as an
  instance of its warranting-stem class (`OPENED BY` stays `C03-131`).

**2026-12-08 (later) — `C14-080` LOCKED on the reviewer's F39 ruling (count it, case-law only; not a §2 amendment), as option A with two amendments:** `C14-11` (the warranty, `MUST`/`REPRESENT`) and `C14-12` (the parenthetical `NOTIFY`). **B1:** `C14-11`'s temporal is `null`, untagged, on the `C04-14`/`C04-15`/`C17-03` precedent, because §3.7's `DURING` needs two bounds and *"the Warranty Period"* is one named period with no faithful encoding. **B2:** `C14-12` keeps span [705:749] with `conditions: []`, because its if-clause (offset 632) lies outside the span and §3.8 requires a condition to be quoted from within it; the clause is recorded in the item's notes. Batch 7 closes at ten items.
