float amount = clamp(StoneMicrograin, 0., 1.6);
float mineral = (Scan.b - 128. / 255.) * 2.;
float lightGrain = smoothstep(.09, .48, mineral);
float pores = smoothstep(.13, .56, -mineral);
return Base * (1. + amount * (.28 * mineral - .13 * pores))
     + float3(.094, .083, .068) * (lightGrain * amount);
