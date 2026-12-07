float amount = clamp(StoneMicrograin, 0., 1.6);
float mineral = (Scan.b - 128. / 255.) * 2.;
float pores = smoothstep(.13, .56, -mineral);
return saturate(Base + amount * (.13 * pores - .043 * smoothstep(.1, .48, mineral)));
