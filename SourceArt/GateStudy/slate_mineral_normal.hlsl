float strength = saturate(SlateMineralRelief) * (1. - smoothstep(1800., 2280., P.x));
float2 slope = (Scan.rg - 128. / 255.) * 2.;
return normalize(float3(Base.xy + slope * (1.9 * strength), Base.z));
