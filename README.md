# Lab Work No. 2: Determinism in Finite Automata, NDFA → DFA Conversion, Chomsky Hierarchy

**Course:** Formal Languages & Finite Automata  
**Author:** Student, Variant 2  
**Date:** March 2026

---

## Table of Contents

1. [Objectives](#objectives)
2. [Theoretical Background](#theoretical-background)
3. [Variant 2 — Input Definition](#variant-2--input-definition)
4. [Task A — Converting FA to Regular Grammar](#task-a--converting-fa-to-regular-grammar)
5. [Task B — Determinism Check](#task-b--determinism-check)
6. [Task C — NDFA to DFA Conversion](#task-c--ndfa-to-dfa-conversion)
7. [Chomsky Hierarchy Classification](#chomsky-hierarchy-classification)
8. [Implementation Details](#implementation-details)
9. [Program Output](#program-output)
10. [Conclusions](#conclusions)

---

## Objectives

- Understand the definition and structure of Finite Automata (FA).
- Implement a function to classify a grammar according to the Chomsky hierarchy.
- Convert the given Finite Automaton (Variant 2) to an equivalent Regular Grammar.
- Determine whether the given FA is deterministic or non-deterministic.
- Implement the subset construction algorithm to convert an NDFA to a DFA.

---

## Theoretical Background

### 1. Finite Automaton

A **Finite Automaton (FA)** is a mathematical model for computation, formally defined as a 5-tuple:

```
M = (Q, Σ, δ, q0, F)
```

Where:

| Symbol | Meaning |
|--------|---------|
| `Q` | A finite, non-empty set of **states** |
| `Σ` | A finite set of input symbols called the **alphabet** |
| `δ` | The **transition function**: `Q × Σ → P(Q)` |
| `q0` | The **initial state**, where `q0 ∈ Q` |
| `F` | The set of **final (accepting) states**, where `F ⊆ Q` |

The automaton reads an input string symbol by symbol, transitioning between states according to `δ`. If after consuming the entire string the automaton is in a state `q ∈ F`, the string is **accepted**; otherwise it is **rejected**.

### 2. Deterministic vs. Non-Deterministic FA

The key distinction between DFA and NDFA lies in the transition function:

**DFA (Deterministic Finite Automaton):**
- For every pair `(state, symbol)`, there is **at most one** target state.
- `δ : Q × Σ → Q` (maps to exactly one state, or is undefined)
- At each step, the next state is fully determined — no ambiguity.

**NDFA (Non-Deterministic Finite Automaton):**
- For some pair `(state, symbol)`, there may be **multiple** possible target states.
- `δ : Q × Σ → P(Q)` (maps to a *set* of states, possibly empty)
- The automaton "branches" into multiple parallel computations.

Despite the apparent difference in power, DFAs and NDFAs are **equivalent** — every language accepted by an NDFA can also be accepted by a DFA. The conversion is done via the **Subset Construction Algorithm**.

### 3. Chomsky Hierarchy

Noam Chomsky classified all formal grammars into four types, each strictly more expressive than the previous:

| Type | Name | Grammar Constraint | Automaton |
|------|------|--------------------|-----------|
| **0** | Unrestricted | No constraints on productions | Turing Machine |
| **1** | Context-Sensitive | `\|α\| ≤ \|β\|` for every `α → β` (no shrinking) | Linear Bounded Automaton |
| **2** | Context-Free | LHS is always a single non-terminal: `A → β` | Pushdown Automaton |
| **3** | Regular | Right-linear: `A → aB` or `A → a`; or Left-linear: `A → Ba` or `A → a` | Finite Automaton |

Each type is a strict subset of the type above it: every Regular language is Context-Free, every Context-Free language is Context-Sensitive, and so on.

### 4. FA → Regular Grammar Conversion

Every FA can be transformed into an equivalent Regular Grammar using the following rules:

- States become **non-terminal symbols** (`VN = Q`)
- Alphabet becomes **terminal symbols** (`VT = Σ`)
- The initial state becomes the **start symbol** (`S = q0`)
- Each transition `δ(A, a) = B` generates the production:
  - `A → aB` (general case — continue reading)
  - `A → a` (if `B` is a final state — string can end here)

This always produces a **right-linear grammar**, which is by definition Type 3.

### 5. Subset Construction (NDFA → DFA)

The **Powerset Construction** (also called Subset Construction) algorithm converts any NDFA into an equivalent DFA:

1. The **start state of the DFA** is the set `{q0}` (the ε-closure of the NDFA start state).
2. For each DFA state (which is a set of NDFA states) and each symbol `a ∈ Σ`, compute `move(S, a) = ∪ δ(q, a)` for all `q ∈ S`.
3. If `move(S, a)` is a non-empty set not yet seen, add it as a new DFA state.
4. A DFA state is **final** if it contains at least one NDFA final state.
5. Repeat until no new DFA states are discovered.

The worst case produces `2^|Q|` DFA states, but in practice many subsets are unreachable.

---

## Variant 2 — Input Definition

The FA for Variant 2 is defined as follows:

```
Q  = {q0, q1, q2, q3, q4}
Σ  = {a, b, c}
F  = {q4}
q0 = q0  (initial state)

Transitions:
  δ(q0, a) = q1
  δ(q1, b) = q2
  δ(q1, b) = q3    ← NON-DETERMINISTIC: same input leads to two states
  δ(q2, c) = q3
  δ(q3, a) = q3
  δ(q3, b) = q4
```

Transition table representation:

| State | `a` | `b` | `c` |
|-------|-----|-----|-----|
| q0 | {q1} | ∅ | ∅ |
| q1 | ∅ | **{q2, q3}** | ∅ |
| q2 | ∅ | ∅ | {q3} |
| q3 | {q3} | {q4} | ∅ |
| q4 | ∅ | ∅ | ∅ |

The non-determinism is immediately visible in the row for `q1` under symbol `b`.

---

## Task A — Converting FA to Regular Grammar

### Method

For every transition `δ(state, symbol) = target` in the FA:
- Add production `state → symbol target` (non-terminal on the right)
- If `target ∈ F` (is a final state), additionally add `state → symbol` (terminal only — the string may end here)

### Derivation for Variant 2

Going through each transition:

```
δ(q0, a) = q1   →   q0 → a q1
δ(q1, b) = q2   →   q1 → b q2
δ(q1, b) = q3   →   q1 → b q3
δ(q2, c) = q3   →   q2 → c q3
δ(q3, a) = q3   →   q3 → a q3
δ(q3, b) = q4   →   q3 → b q4   (and q3 → b, since q4 ∈ F)
```

### Resulting Grammar

```
G = (VN, VT, P, S)
VN = {q0, q1, q2, q3, q4}
VT = {a, b, c}
S  = q0

Productions P:
  q0 → a q1
  q1 → b q2
  q1 → b q3
  q2 → c q3
  q3 → a q3
  q3 → b
  q3 → b q4
```

### Example Derivation

Tracing the string `"abab"` through the grammar:

```
q0 → a q1
   → a b q3        (using q1 → b q3)
   → a b a q3      (using q3 → a q3)
   → a b a b       (using q3 → b)    ✓ accepted
```

This is a **right-linear regular grammar** (Type 3): every production is of the form `A → aB` (terminal followed by non-terminal) or `A → a` (single terminal). There are no productions where a terminal symbol appears to the left of a non-terminal.

---

## Task B — Determinism Check

### Analysis

To check determinism, we examine every key `(state, symbol)` in the transition function and verify whether it maps to more than one state:

```
δ(q0, a) = [q1]        → 1 target  ✓
δ(q1, b) = [q2, q3]   → 2 targets ✗  NON-DETERMINISTIC!
δ(q2, c) = [q3]        → 1 target  ✓
δ(q3, a) = [q3]        → 1 target  ✓
δ(q3, b) = [q4]        → 1 target  ✓
```

**Conclusion:** The automaton is **NON-DETERMINISTIC**. The single violation is `δ(q1, b) = {q2, q3}` — when in state `q1` and reading `b`, the automaton could transition to either `q2` or `q3`, with no deterministic rule for choosing.

This means the automaton does not model a "machine" in the classical sense — it simultaneously explores both possibilities. To simulate it computationally, we must either track all active states in parallel, or convert it to a DFA first.

---

## Task C — NDFA to DFA Conversion

### Algorithm: Subset Construction

We treat sets of NDFA states as single DFA states. The algorithm uses a worklist (set of unprocessed states).

**Step 1: Initialize**
```
Start DFA state D0 = {q0}
Worklist = [D0]
DFA states = {D0}
```

**Step 2: Process D0 = {q0}**
```
  move({q0}, a) = {q1}  → new state D1 = {q1}
  move({q0}, b) = {}    → skip (dead state)
  move({q0}, c) = {}    → skip
```

**Step 3: Process D1 = {q1}**
```
  move({q1}, a) = {}         → skip
  move({q1}, b) = {q2, q3}  → new state D2 = {q2, q3}
  move({q1}, c) = {}         → skip
```

**Step 4: Process D2 = {q2, q3}**

This is the critical step — here we resolve the non-determinism by computing all states reachable from **both** `q2` and `q3`:
```
  move({q2, q3}, a) = move(q2,a) ∪ move(q3,a) = {} ∪ {q3} = {q3}  → D3 = {q3}
  move({q2, q3}, b) = move(q2,b) ∪ move(q3,b) = {} ∪ {q4} = {q4}  → D4 = {q4}
  move({q2, q3}, c) = move(q2,c) ∪ move(q3,c) = {q3} ∪ {}  = {q3} → already D3
```

**Step 5: Process D3 = {q3}**
```
  move({q3}, a) = {q3}  → already D3 (self-loop)
  move({q3}, b) = {q4}  → already D4
  move({q3}, c) = {}    → skip
```

**Step 6: Process D4 = {q4}**
```
  move({q4}, a) = {}  → skip
  move({q4}, b) = {}  → skip
  move({q4}, c) = {}  → skip
  (D4 is a final state since q4 ∈ F_NDFA)
```

No new states discovered — algorithm terminates.

### Result: DFA State Mapping

| DFA State | NDFA Subset | Is Final? |
|-----------|-------------|-----------|
| D0 | {q0} | No |
| D1 | {q1} | No |
| **D2** | **{q2, q3}** | No — merges the non-deterministic branch |
| D3 | {q3} | No |
| D4 | {q4} | **Yes** — contains q4 ∈ F |

### Result: DFA Transition Table

| DFA State | `a` | `b` | `c` |
|-----------|-----|-----|-----|
| D0 | D1 | — | — |
| D1 | — | D2 | — |
| **D2** | D3 | D4 | D3 |
| D3 | D3 | D4 | — |
| D4 | — | — | — |

### Final DFA Definition

```
Q_DFA = {D0, D1, D2, D3, D4}
Σ     = {a, b, c}
q0    = D0
F_DFA = {D4}

δ(D0, a) = D1
δ(D1, b) = D2
δ(D2, a) = D3
δ(D2, b) = D4
δ(D2, c) = D3
δ(D3, a) = D3
δ(D3, b) = D4
```

The resulting DFA is **deterministic**: every `(state, symbol)` pair has at most one target. The non-determinism has been eliminated by the merged state `D2 = {q2, q3}`.

---

## Chomsky Hierarchy Classification

### Classification Logic

The `classify_chomsky()` method evaluates every production in the grammar and applies a series of flags that get set to `False` when a constraint is violated. The final type is determined by which flags remain `True`.

| Flag | Check |
|------|-------|
| `is_right_linear` | Every `rhs` matches `A → aB` or `A → a` or `A → ε` |
| `is_left_linear` | Every `rhs` matches `A → Ba` or `A → a` or `A → ε` |
| `is_type2` | Every LHS is a member of `VN` (single non-terminal) |
| `is_type1` | For every `α → β`: `\|β\| ≥ \|α\|` (no shrinking, except ε from start) |

### Classification Examples

| Grammar | Productions | Type |
|---------|-------------|------|
| G₃ | `S → aA`, `A → bS \| b` | **Type 3** — right-linear |
| G₂ | `S → aSb \| ab \| SS` | **Type 2** — CFG, LHS is always a single NT |
| G₁ | `S → aSb \| ab` | **Type 2** — also CFG (no length-reducing rules) |
| G₀ | `AB → BA` | **Type 1** — LHS has two symbols, not a single NT |

Note: Type 1 check for `AB → BA` resolves as Type 1 (not Type 0) because `|AB| = |BA| = 2` — no length reduction.

---

## Implementation Details

### Project Structure

```
lab2/
├── src/
│   ├── grammar.py           # Grammar class: construction + Chomsky classification
│   ├── finite_automaton.py  # FiniteAutomaton class: FA→Grammar, DFA check, NDFA→DFA
│   └── main.py              # Client / demo script
└── REPORT.md
```

---

### `grammar.py` — Grammar Class

The `Grammar` class stores a formal grammar and can classify it in the Chomsky hierarchy.

```python
class Grammar:
    def __init__(self, VN, VT, P, S):
        self.VN = set(VN)   # Non-terminal symbols
        self.VT = set(VT)   # Terminal symbols
        self.P  = P         # Productions: {lhs: [rhs1, rhs2, ...]}
        self.S  = S         # Start symbol
```

#### `classify_chomsky()` — Full Implementation

The method iterates over all productions and progressively eliminates type candidates:

```python
def classify_chomsky(self):
    """Classify grammar according to Chomsky hierarchy (Types 0-3)."""
    is_right_linear = True
    is_left_linear  = True
    is_type2        = True
    is_type1        = True

    for lhs, productions in self.P.items():
        # Type 2 check: LHS must be a member of VN (single non-terminal)
        if lhs not in self.VN:
            is_type2        = False
            is_right_linear = False
            is_left_linear  = False

        for rhs in productions:
            # Type 1 check: RHS must not be shorter than LHS (no shrinking)
            if rhs != '' and len(rhs) < len(lhs):
                is_type1 = False

            if not is_type2:
                continue  # No point checking linearity for non-Type-2 grammars

            # Type 3 checks for right-linear and left-linear patterns:
            if rhs == '':
                pass  # ε-productions are allowed

            elif len(rhs) == 1:
                # Single symbol on RHS must be a terminal
                if rhs not in self.VT:
                    is_right_linear = False
                    is_left_linear  = False

            elif len(rhs) == 2:
                # Right-linear: A → aB  (terminal then non-terminal)
                if not (rhs[0] in self.VT and rhs[1] in self.VN):
                    is_right_linear = False
                # Left-linear: A → Ba  (non-terminal then terminal)
                if not (rhs[0] in self.VN and rhs[1] in self.VT):
                    is_left_linear = False

            else:
                # Multi-character symbols (e.g., state names like 'q0', 'q1')
                # Try every possible split point to find a valid aB or Ba pattern
                found_right = any(
                    rhs[:i] in self.VT and rhs[i:] in self.VN
                    for i in range(1, len(rhs))
                )
                found_left = any(
                    rhs[:i] in self.VN and rhs[i:] in self.VT
                    for i in range(1, len(rhs))
                )
                if not found_right: is_right_linear = False
                if not found_left:  is_left_linear  = False

    # Return the most specific type that still holds
    if is_right_linear or is_left_linear:
        return "Type 3 (Regular Grammar)"
    elif is_type2:
        return "Type 2 (Context-Free Grammar)"
    elif is_type1:
        return "Type 1 (Context-Sensitive Grammar)"
    else:
        return "Type 0 (Unrestricted Grammar)"
```

**Why check both right-linear and left-linear?** A grammar is Type 3 if it is *either* consistently right-linear *or* consistently left-linear. Mixing both in the same grammar does not make it regular.

**Why handle multi-character symbols separately?** When a grammar is derived from an FA, state names like `q0`, `q1` are used directly as non-terminals. A production `q0 → a q1` has 5 characters in its RHS, but still represents `A → aB`. The split-search handles this case.

---

### `finite_automaton.py` — FiniteAutomaton Class

#### `is_deterministic()` — Determinism Check

The simplest of the three methods: scan all transitions and return `False` the moment any has more than one target:

```python
def is_deterministic(self):
    """Return True if FA is deterministic (each (state,symbol) -> at most one state)."""
    for (state, symbol), targets in self.delta.items():
        if len(targets) > 1:
            return False
    return True
```

**How it works:** The transition function is stored as a dictionary where each key is a `(state, symbol)` pair and the value is a *list* of target states. A DFA would always have lists of length ≤ 1. If any list has length > 1, the FA is non-deterministic.

For Variant 2, the check finds `('q1', 'b'): ['q2', 'q3']` and returns `False` immediately.

---

#### `to_regular_grammar()` — FA to Grammar Conversion

Iterates over all transitions and applies the two production rules described in the theory section:

```python
def to_regular_grammar(self):
    """Convert FA to equivalent right-linear regular grammar."""
    VN = set(self.Q)       # States become non-terminals
    VT = set(self.sigma)   # Alphabet becomes terminals
    S  = self.q0           # Initial state becomes start symbol
    P  = {q: [] for q in self.Q}

    for (state, symbol), targets in self.delta.items():
        for t in targets:
            if t in self.F:
                # Target is a final state: we can stop here → A → a
                P[state].append(symbol)
            # General case: continue reading → A → aB
            P[state].append(symbol + t)

    return Grammar(VN, VT, P, S)
```

**Important detail:** When `t ∈ F`, we add *both* `state → symbol` (termination) *and* `state → symbol + t` (continuation). This is necessary because `t` might itself have outgoing transitions — the language may include strings that continue beyond reaching a final state.

For example, `δ(q3, b) = q4` and `q4 ∈ F`:
- `q3 → b` is added (string can end after reading `b`)
- `q3 → b q4` is also added (allows continuation if `q4` had further transitions)

---

#### `ndfa_to_dfa()` — Subset Construction

The most complex method. It builds the DFA by tracking reachable subsets of NDFA states:

```python
def ndfa_to_dfa(self):
    """Convert NDFA to DFA using the Subset Construction algorithm."""

    def move(states, symbol):
        """Compute the set of states reachable from 'states' on 'symbol'."""
        result = set()
        for s in states:
            result.update(self.delta.get((s, symbol), []))
        return frozenset(result)

    # --- Phase 1: Build DFA states (as frozensets of NDFA states) ---
    start    = frozenset({self.q0})
    unmarked = [start]           # Worklist of unprocessed DFA states
    dfa_states = {start}
    dfa_delta  = {}
    dfa_final  = set()

    if start & self.F:           # Start state is final if it contains an NDFA final state
        dfa_final.add(start)

    while unmarked:
        current = unmarked.pop()
        for symbol in self.sigma:
            next_states = move(current, symbol)
            if not next_states:
                continue         # Skip dead (empty) transitions
            dfa_delta[(current, symbol)] = [next_states]
            if next_states not in dfa_states:
                dfa_states.add(next_states)
                unmarked.append(next_states)
                if next_states & self.F:
                    dfa_final.add(next_states)

    # --- Phase 2: Rename frozenset states to readable labels D0, D1, ... ---
    state_list = sorted(dfa_states, key=lambda s: sorted(s))
    name_map   = {s: "D" + str(i) for i, s in enumerate(state_list)}

    Q_dfa     = set(name_map.values())
    delta_dfa = {(name_map[src], sym): [name_map[dst]]
                 for (src, sym), [dst] in dfa_delta.items()}
    F_dfa     = {name_map[s] for s in dfa_final}
    q0_dfa    = name_map[start]

    return FiniteAutomaton(Q_dfa, self.sigma, delta_dfa, q0_dfa, F_dfa), name_map, state_list
```

**Key design decisions:**

- `frozenset` is used for DFA states because sets are hashable in this form and can be used as dictionary keys. This makes the `dfa_states` membership check O(1).
- The `move()` helper computes the union of all transitions from a set of states, which is the core operation of subset construction.
- Phase 2 (renaming) is purely cosmetic but essential for readability — `frozenset({'q2', 'q3'})` becomes the clean label `D2`.
- Dead transitions (empty `move` result) are simply skipped. The resulting DFA is implicitly a "partial DFA" — transitions to an implicit dead/trap state are omitted for clarity.

---

### `main.py` — Client Script

The client instantiates the Variant 2 automaton and calls all the methods in sequence:

```python
from finite_automaton import FiniteAutomaton
from grammar import Grammar

# Variant 2 definition
Q     = {'q0', 'q1', 'q2', 'q3', 'q4'}
sigma = {'a', 'b', 'c'}
F     = {'q4'}
delta = {
    ('q0', 'a'): ['q1'],
    ('q1', 'b'): ['q2', 'q3'],   # Non-deterministic transition
    ('q2', 'c'): ['q3'],
    ('q3', 'a'): ['q3'],
    ('q3', 'b'): ['q4'],
}

ndfa = FiniteAutomaton(Q, sigma, delta, 'q0', F)

# Task b: check determinism
print(ndfa.is_deterministic())        # → False

# Task a: convert to grammar
grammar = ndfa.to_regular_grammar()
print(grammar.classify_chomsky())     # → "Type 3 (Regular Grammar)"

# Task c: convert to DFA
dfa, name_map, _ = ndfa.ndfa_to_dfa()
print(dfa.is_deterministic())         # → True
```

---

## Program Output

Running `python main.py` produces the following output:

```
============================================================
ORIGINAL NDFA (Variant 2)
============================================================
FA = (Q, Σ, δ, q0, F)
Q  = ['q0', 'q1', 'q2', 'q3', 'q4']
Σ  = ['a', 'b', 'c']
q0 = q0
F  = ['q4']
δ:
  δ(q0, a) = ['q1']
  δ(q1, b) = ['q2', 'q3']
  δ(q2, c) = ['q3']
  δ(q3, a) = ['q3']
  δ(q3, b) = ['q4']

============================================================
DETERMINISM CHECK
============================================================
Is deterministic: False
Reason: δ(q1, b) has two targets [q2, q3] — non-deterministic!

============================================================
CONVERTED REGULAR GRAMMAR
============================================================
G = (VN, VT, P, S)
VN = {'q0', 'q1', 'q2', 'q3', 'q4'}
VT = {'a', 'b', 'c'}
S  = q0
P:
  q0 → a q1
  q1 → b q2
  q1 → b q3
  q2 → c q3
  q3 → a q3
  q3 → b
  q3 → b q4

Chomsky classification: Type 3 (Regular Grammar)

============================================================
CHOMSKY HIERARCHY CLASSIFICATION EXAMPLES
============================================================
G0 (AB->BA): Type 1 (Context-Sensitive Grammar)
G1 (S->aSb): Type 2 (Context-Free Grammar)
G2 (S->aSb|ab|SS): Type 2 (Context-Free Grammar)
G3 (right-linear): Type 3 (Regular Grammar)

============================================================
NDFA → DFA CONVERSION (Subset Construction)
============================================================
State mapping (DFA state : NDFA subset):
  D0 = {'q0'}
  D1 = {'q1'}
  D2 = {'q2', 'q3'}
  D3 = {'q3'}
  D4 = {'q4'}

FA = (Q, Σ, δ, q0, F)
Q  = ['D0', 'D1', 'D2', 'D3', 'D4']
Σ  = ['a', 'b', 'c']
q0 = D0
F  = ['D4']
δ:
  δ(D0, a) = ['D1']
  δ(D1, b) = ['D2']
  δ(D2, a) = ['D3']
  δ(D2, b) = ['D4']
  δ(D2, c) = ['D3']
  δ(D3, a) = ['D3']
  δ(D3, b) = ['D4']

Is DFA deterministic: True
```

---

## Conclusions

1. **The Variant 2 automaton is non-deterministic.** The transition `δ(q1, b) = {q2, q3}` creates ambiguity — from state `q1` on input `b`, two target states are possible. This violates the DFA condition that each `(state, symbol)` pair maps to at most one state.

2. **Converting an FA to a regular grammar is straightforward.** Each FA transition maps directly to a right-linear production rule. The resulting grammar for Variant 2 is correctly classified as **Type 3 (Regular Grammar)** by the Chomsky classifier, confirming the theoretical equivalence between finite automata and regular grammars.

3. **The subset construction algorithm successfully eliminates non-determinism.** The critical step was constructing state `D2 = {q2, q3}`, which merges the two possible targets of the non-deterministic transition. From `D2`, every transition is unique and deterministic. The resulting DFA has the same number of states (5) as the original NDFA — no state explosion occurred in this variant.

4. **The Chomsky classification algorithm works by ruling out types from the most specific (Type 3) to the most general (Type 0).** Using boolean flags that get invalidated when constraints are violated, the method correctly identifies right-linear, left-linear, context-free, context-sensitive, and unrestricted grammars.

5. **DFAs and NDFAs accept the same class of languages (Regular Languages).** The conversion proves this equivalence constructively — the DFA produced in Task C accepts exactly the same strings as the original NDFA.
