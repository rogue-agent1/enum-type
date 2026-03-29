#!/usr/bin/env python3
"""enum_type - Algebraic enum/variant types with pattern matching."""
import sys

class Variant:
    def __init__(self, tag, *args):
        self.tag = tag
        self.args = args
    def __repr__(self): return f"{self.tag}({', '.join(map(repr, self.args))})" if self.args else self.tag
    def __eq__(self, other): return isinstance(other, Variant) and self.tag == other.tag and self.args == other.args

class Enum:
    def __init__(self, name, variants):
        self.name = name
        self.variants = variants  # {tag: arity}
    def __call__(self, tag, *args):
        if tag not in self.variants: raise ValueError(f"Unknown variant {tag}")
        expected = self.variants[tag]
        if len(args) != expected: raise TypeError(f"{tag} expects {expected} args, got {len(args)}")
        return Variant(tag, *args)

def match(variant, cases, default=None):
    if variant.tag in cases:
        handler = cases[variant.tag]
        return handler(*variant.args)
    if default: return default(variant)
    raise ValueError(f"No match for {variant.tag}")

def test():
    Option = Enum("Option", {"Some": 1, "None": 0})
    s = Option("Some", 42)
    n = Option("None")
    assert s.tag == "Some" and s.args == (42,)
    r = match(s, {"Some": lambda v: v + 1, "None": lambda: 0})
    assert r == 43
    r2 = match(n, {"Some": lambda v: v, "None": lambda: 0})
    assert r2 == 0
    Result = Enum("Result", {"Ok": 1, "Err": 1})
    ok = Result("Ok", "data")
    err = Result("Err", "fail")
    assert match(ok, {"Ok": lambda v: v.upper(), "Err": lambda e: e}) == "DATA"
    assert match(err, {"Ok": lambda v: v, "Err": lambda e: f"error: {e}"}) == "error: fail"
    try: Option("Some"); assert False
    except TypeError: pass
    print("enum_type: all tests passed")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("Usage: enum_type.py --test")
