// Red and green describe the two area lights. Blue is the oblique canopy shade.
float2 uv = (Position.xy - float2(1740., -255.)) / float2(1000., 510.);
float2 margin = min(uv, 1. - uv);
float weight = smoothstep(0., .095, min(margin.x, margin.y));
float3 foliage = Texture2DSample(GateLeafMask, GateLeafMaskSampler, saturate(uv)).rgb;
float occlusion = smoothstep(.037, .44, max(foliage.r, .72 * foliage.g));
float reach = smoothstep(1840., 2010., Position.x) * (1. - smoothstep(2385., 2550., Position.x));
float canopy = smoothstep(.10, .63, foliage.b) * reach;
occlusion = 1. - (1. - occlusion) * (1. - .85 * canopy);
return float2(occlusion, weight);
