float depth = smoothstep(.24, .82, saturate(Depth));
float neutral = dot(Base, float3(.2126, .7152, .0722));
float3 tint = neutral * lerp(float3(.44, .43, .40), float3(.70, .69, .65), depth);
return lerp(Base, tint, saturate(ApronShoreTransmission));
