from finite_automaton import FiniteAutomaton
from grammar import Grammar

# ─────────────────────────────────────────────
# Variant 2 definition
# Q = {q0,q1,q2,q3,q4}, Σ = {a,b,c}, F = {q4}
# δ(q0,a)=q1, δ(q1,b)=q2, δ(q1,b)=q3,
# δ(q2,c)=q3, δ(q3,a)=q3, δ(q3,b)=q4
# ─────────────────────────────────────────────

Q     = {'q0', 'q1', 'q2', 'q3', 'q4'}
sigma = {'a', 'b', 'c'}
F     = {'q4'}
delta = {
    ('q0', 'a'): ['q1'],
    ('q1', 'b'): ['q2', 'q3'],   
    ('q2', 'c'): ['q3'],
    ('q3', 'a'): ['q3'],
    ('q3', 'b'): ['q4'],
}

ndfa = FiniteAutomaton(Q, sigma, delta, 'q0', F)

print("ORIGINAL NDFA (Variant 2)")
print(ndfa)

# ── Task b: Determinism check ──

print("DETERMINISM CHECK")

det = ndfa.is_deterministic()
print(f"Is deterministic: {det}")
if not det:
    print("Reason: δ(q1, b) has two targets [q2, q3] — non-deterministic!")

# ── Task a: Convert FA to Regular Grammar ──
print("CONVERTED REGULAR GRAMMAR")
grammar = ndfa.to_regular_grammar()
print(grammar)
print(f"\nChomsky classification: {grammar.classify_chomsky()}")

# ── Grammar classification demo ──
print("CHOMSKY HIERARCHY CLASSIFICATION EXAMPLES")

# Type 0
g0 = Grammar({'S','A','B'}, {'a','b'}, {'AB': ['BA'], 'S': ['AB']}, 'S')
print(f"G0 (AB->BA): {g0.classify_chomsky()}")

# Type 1
g1 = Grammar({'S','A'}, {'a','b'}, {'S': ['aSb', 'ab']}, 'S')
print(f"G1 (S->aSb): {g1.classify_chomsky()}")

# Type 2
g2 = Grammar({'S'}, {'a','b'}, {'S': ['aSb', 'ab', 'SS']}, 'S')
print(f"G2 (S->aSb|ab|SS): {g2.classify_chomsky()}")

# Type 3
g3 = Grammar({'S','A'}, {'a','b'}, {'S': ['aA'], 'A': ['bS', 'b']}, 'S')
print(f"G3 (right-linear): {g3.classify_chomsky()}")

# ── Task c: NDFA to DFA ──
print("NDFA → DFA CONVERSION (Subset Construction)")
dfa, name_map, state_list = ndfa.ndfa_to_dfa()

print("State mapping (DFA state : NDFA subset):")
for frozen, name in sorted(name_map.items(), key=lambda x: x[1]):
    print(f"  {name} = {set(frozen)}")

print()
print(dfa)
print(f"\nIs DFA deterministic: {dfa.is_deterministic()}")
