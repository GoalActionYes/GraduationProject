"""Build the sparse bamboo at the broken lime plaster on the west wall."""

from courtyard_gate_bamboo import build

# Position in metres relative to the verge pivot, height, lean and stem radius.
WALL_CULMS = (
    (.05, -.16, 2.98, .24, .46, .029),
    (.41, -.09, 3.22, .14, .48, .034),
    (.88, -.22, 2.61, -.14, .38, .026),
    (.74, -.10, 3.45, .35, .41, .026),
)

if __name__ == "__main__":
    build(WALL_CULMS, "CourtyardWestWallBambooCulms", "CourtyardWestWallBambooSprays")
