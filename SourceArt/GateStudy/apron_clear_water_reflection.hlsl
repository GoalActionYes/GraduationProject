// Preserve the reflected treetops in deeper water and suppress the pale rim.
float clearShoulder = (1. - smoothstep(.40, .89, FilmDepth))
                    * (1. - smoothstep(.16, .82, BankDistance));
float reflectedRim = saturate(ApronEdgeClarity) * clearShoulder;
float viewDown = smoothstep(.27, .73, saturate(R.z));
float steepDiffuse = saturate(ApronEdgeClarity) * viewDown * (1. - .62 * wetCenter);
reflectedCourt *= lerp(float3(1.,1.,1.), float3(.63,.51,.36), reflectedRim);
reflectedCourt *= 1. - .53 * steepDiffuse;
