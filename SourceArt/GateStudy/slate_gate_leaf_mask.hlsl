// Each channel contains occlusion averaged across one existing area light.
float2 uv = (Position.xy - float2(1740., -255.)) / float2(1000., 510.);
float2 margin = min(uv, 1. - uv);
float weight = smoothstep(0., .095, min(margin.x, margin.y));
float2 foliage = Texture2DSample(GateLeafMask, GateLeafMaskSampler, saturate(uv)).rg;
float occlusion = smoothstep(.037, .44, max(foliage.r, .72 * foliage.g));
return float2(occlusion, weight);
