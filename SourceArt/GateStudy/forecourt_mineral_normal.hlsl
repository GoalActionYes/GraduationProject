float amount = clamp(StoneMicrograin, 0., 1.6);
float2 slope = (Scan.rg - 128. / 255.) * 2.;
return normalize(float3(Base.xy + slope * (1.45 * amount), Base.z));
