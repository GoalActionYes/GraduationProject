float nearStone = (1. - smoothstep(1710., 2080., P.x));
float2 gradient = (Relief.rg - 128. / 255.) * 2.;
return normalize(float3(Base.xy - gradient * (.29 * SlateCleavage * nearStone), Base.z));
