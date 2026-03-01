class Grammar:
    def __init__(self, VN, VT, P, S):
        self.VN = set(VN)
        self.VT = set(VT)
        self.P = P
        self.S = S

    def classify_chomsky(self):
        """Classify grammar according to Chomsky hierarchy (Types 0-3)."""
        is_right_linear = True
        is_left_linear = True
        is_type2 = True
        is_type1 = True

        for lhs, productions in self.P.items():
            # Type 2 check: LHS must be a single non-terminal symbol
            if lhs not in self.VN:
                is_type2 = False
                is_right_linear = False
                is_left_linear = False

            for rhs in productions:
                # Type 1: len(rhs) >= len(lhs), except ε-productions from start
                if rhs != '' and len(rhs) < len(lhs):
                    is_type1 = False

                if not is_type2:
                    continue

                # Type 3 right-linear: A -> aB or A -> a or A -> ε
                if rhs == '':
                    pass  # ε-production OK
                elif len(rhs) == 1:
                    if rhs not in self.VT:
                        is_right_linear = False
                        is_left_linear = False
                elif len(rhs) == 2:
                    if not (rhs[0] in self.VT and rhs[1] in self.VN):
                        is_right_linear = False
                    if not (rhs[0] in self.VN and rhs[1] in self.VT):
                        is_left_linear = False
                else:
                    # Could still be right/left linear if symbols are multi-char (FA states)
                    # Try to match: terminal + non-terminal (right) or non-terminal + terminal (left)
                    found_right = False
                    for split in range(1, len(rhs)):
                        t_part = rhs[:split]
                        n_part = rhs[split:]
                        if t_part in self.VT and n_part in self.VN:
                            found_right = True
                            break
                    if not found_right:
                        is_right_linear = False

                    found_left = False
                    for split in range(1, len(rhs)):
                        n_part = rhs[:split]
                        t_part = rhs[split:]
                        if n_part in self.VN and t_part in self.VT:
                            found_left = True
                            break
                    if not found_left:
                        is_left_linear = False

        if is_right_linear or is_left_linear:
            return "Type 3 (Regular Grammar)"
        elif is_type2:
            return "Type 2 (Context-Free Grammar)"
        elif is_type1:
            return "Type 1 (Context-Sensitive Grammar)"
        else:
            return "Type 0 (Unrestricted Grammar)"

    def __str__(self):
        lines = ["G = (VN, VT, P, S)"]
        lines.append(f"VN = {self.VN}")
        lines.append(f"VT = {self.VT}")
        lines.append(f"S  = {self.S}")
        lines.append("P:")
        for lhs, prods in self.P.items():
            for rhs in prods:
                lines.append(f"  {lhs} -> {rhs if rhs else 'ε'}")
        return "\n".join(lines)
