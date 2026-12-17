Maximize
 obj: x0 + x1 + x2 + x3 + x4 - 0.75 z
Subject To
 edge01: x0 + x1 <= 1
 edge12: x1 + x2 <= 1
 edge23: x2 + x3 <= 1
 edge34: x3 + x4 <= 1
 gate: x4 + x0 - z <= 1
Binary
 x0 x1 x2 x3 x4 z
End
