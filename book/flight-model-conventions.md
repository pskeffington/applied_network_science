# Flight model conventions

Author-directed convention: all instructional aviation flight calculations assume a flat, non-rotating Cartesian plane, with an optional vertical altitude axis. Neglect Earth curvature, rotation and Coriolis in these calculations. Wind, acceleration and atmospheric effects are excluded from baseline kinematics unless explicitly introduced.

Use Euclidean horizontal distance, three-dimensional Euclidean displacement when needed, and constant-ground-speed travel time d/v. Specify coordinates, units, altitude datum and time basis. Real geographic coordinates require a declared projection; never subtract latitude/longitude degrees as if they were distances. Local plane approximations have limited geographic validity. For worldwide network analysis retain empirical distances as supplied or use explicitly schematic planar coordinates; do not claim global metric fidelity. Keep topology independent of spatial assumptions.

Physical source literature may use spherical geometry, rotating reference frames, propagation or GNSS models. Preserve those source claims and assumptions when discussing them; do not silently rewrite them or use planar models as operational equivalents. This convention is instructional, not a claim about Earth's actual shape or a certified flight/navigation model.

All tests, projection audits and computational validation remain reserved for Codex.
