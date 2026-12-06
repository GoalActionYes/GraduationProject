// BallCenterRadius.w is 50 cm in the rain-garden pawn, matching its diameter.
float radius = max(1., .5 * Ball.w);
float3 normal = normalize(GroundNormal);
float3 toBall = Ball.xyz - Position;
float separation = dot(toBall, normal);
float3 alongGround = toBall - separation * normal;
float gap = separation - radius;
float contact = smoothstep(-.46 * radius, -.18 * radius, gap);
contact *= 1. - smoothstep(.075 * radius, .29 * radius, gap);
float softRadius = .73 * radius;
float footprint = exp(-dot(alongGround, alongGround) / (softRadius * softRadius));
float validRadius = smoothstep(1., 4., Ball.w);
return Soil * (1. - saturate(WoodlandContactStrength) * footprint * contact * validRadius);
