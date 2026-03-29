from enum_type import Enum, match, Variant
class Dir(Enum):
    UP = 1; DOWN = 2; LEFT = 3; RIGHT = 4
assert Dir.UP.value == 1
assert len(Dir) == 4
assert Dir.UP in Dir
r = match(Dir.UP, {Dir.UP: "up", Dir.DOWN: "down"})
assert r == "up"
v = Variant("Some", 42)
assert v.tag == "Some"
assert v == "Some"
print("Enum tests passed")