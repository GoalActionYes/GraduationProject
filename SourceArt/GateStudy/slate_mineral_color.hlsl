float strength = saturate(SlateMineralRelief) * (1. - smoothstep(1800., 2280., P.x));
float pores = (Scan.b - 128. / 255.) * 2.;
return Base * (1. + .48 * strength * pores);
