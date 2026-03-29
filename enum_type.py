#!/usr/bin/env python3
"""Enum with pattern matching. Zero dependencies."""
import sys

class EnumMeta(type):
    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        members = {}
        for key, value in namespace.items():
            if not key.startswith("_") and not callable(value) and not isinstance(value, (classmethod, staticmethod)):
                member = EnumMember(key, value, cls)
                members[key] = member
                setattr(cls, key, member)
        cls._members = members
        return cls

    def __iter__(cls):
        return iter(cls._members.values())

    def __contains__(cls, item):
        return item in cls._members.values()

    def __len__(cls):
        return len(cls._members)

class EnumMember:
    def __init__(self, name, value, enum_cls):
        self.name = name
        self.value = value
        self._enum_cls = enum_cls

    def __repr__(self):
        return f"{self._enum_cls.__name__}.{self.name}"

    def __eq__(self, other):
        if isinstance(other, EnumMember):
            return self.name == other.name and self._enum_cls is other._enum_cls
        return self.value == other

    def __hash__(self):
        return hash((self._enum_cls.__name__, self.name))

class Enum(metaclass=EnumMeta):
    pass

def match(value, cases, default=None):
    for pattern, result in cases.items():
        if value == pattern:
            return result() if callable(result) else result
    if default is not None:
        return default() if callable(default) else default
    raise ValueError(f"No match for {value}")

class Variant:
    def __init__(self, tag, *args, **kwargs):
        self.tag = tag
        self.args = args
        self.kwargs = kwargs

    def __repr__(self):
        if self.args:
            return f"{self.tag}({', '.join(repr(a) for a in self.args)})"
        return self.tag

    def __eq__(self, other):
        if isinstance(other, str): return self.tag == other
        if isinstance(other, Variant): return self.tag == other.tag and self.args == other.args
        return NotImplemented

if __name__ == "__main__":
    class Color(Enum):
        RED = 1
        GREEN = 2
        BLUE = 3
    print(list(Color))
    result = match(Color.RED, {Color.RED: "red!", Color.GREEN: "green!"})
    print(result)
