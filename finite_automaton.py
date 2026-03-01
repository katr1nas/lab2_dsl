from grammar import Grammar

class FiniteAutomaton:
    def __init__(self, Q, sigma, delta, q0, F):
        """
        Q      - set of states
        sigma  - alphabet
        delta  - transition function: dict {(state, symbol): [list of states]}
        q0     - initial state
        F      - set of final states
        """
        self.Q = Q
        self.sigma = sigma
        self.delta = delta
        self.q0 = q0
        self.F = F

    def is_deterministic(self):
        """Return True if FA is deterministic (each (state,symbol) -> exactly one state)."""
        for (state, symbol), targets in self.delta.items():
            if len(targets) > 1:
                return False
        return True

    def to_regular_grammar(self):
        """Convert FA to right-linear regular grammar."""
        VN = set(self.Q)
        VT = set(self.sigma)
        S = self.q0
        P = {q: [] for q in self.Q}

        for (state, symbol), targets in self.delta.items():
            for t in targets:
                if t in self.F:
                    P[state].append(symbol)          # A -> a  (final state reached)
                P[state].append(symbol + t)          # A -> aB

        return Grammar(VN, VT, P, S)

    def ndfa_to_dfa(self):
        """Convert NDFA to DFA using subset construction."""
        from itertools import chain

        def epsilon_closure(states):
            return frozenset(states)  # No epsilon transitions in this FA

        def move(states, symbol):
            result = set()
            for s in states:
                result.update(self.delta.get((s, symbol), []))
            return frozenset(result)

        start = epsilon_closure({self.q0})
        unmarked = [start]
        dfa_states = {start}
        dfa_delta = {}
        dfa_final = set()

        if start & self.F:
            dfa_final.add(start)

        while unmarked:
            current = unmarked.pop()
            for symbol in self.sigma:
                next_states = move(current, symbol)
                if not next_states:
                    continue
                next_frozen = epsilon_closure(next_states)
                dfa_delta[(current, symbol)] = [next_frozen]
                if next_frozen not in dfa_states:
                    dfa_states.add(next_frozen)
                    unmarked.append(next_frozen)
                    if next_frozen & self.F:
                        dfa_final.add(next_frozen)

        # Rename states for readability
        state_list = sorted(dfa_states, key=lambda s: sorted(s))
        name_map = {}
        for i, s in enumerate(state_list):
            name_map[s] = "D" + str(i)

        Q_dfa = set(name_map.values())
        delta_dfa = {}
        for (src, sym), [dst] in dfa_delta.items():
            delta_dfa[(name_map[src], sym)] = [name_map[dst]]

        F_dfa = {name_map[s] for s in dfa_final}
        q0_dfa = name_map[start]

        return FiniteAutomaton(Q_dfa, self.sigma, delta_dfa, q0_dfa, F_dfa), name_map, state_list

    def __str__(self):
        lines = ["FA = (Q, Σ, δ, q0, F)"]
        lines.append(f"Q  = {sorted(self.Q)}")
        lines.append(f"Σ  = {sorted(self.sigma)}")
        lines.append(f"q0 = {self.q0}")
        lines.append(f"F  = {sorted(self.F)}")
        lines.append("δ:")
        for (state, sym), targets in sorted(self.delta.items()):
            lines.append(f"  δ({state}, {sym}) = {targets}")
        return "\n".join(lines)
