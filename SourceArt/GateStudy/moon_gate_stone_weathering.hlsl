float2 uv = float2(P.y + .17 * P.x, P.z - .11 * P.x);
float large = sin(uv.x * .152 + 2.1 * sin(uv.y * .103))
            * cos(uv.y * .174 - 1.7 * cos(uv.x * .097));
float flecks = sin(uv.x * .403 + uv.y * .231 + 1.3 * sin(uv.y * .151))
             * sin(uv.y * .337 - uv.x * .290 + 1.4 * cos(uv.x * .174));
float footprint = max(length(ddx(uv)), length(ddy(uv)));
flecks *= 1. - smoothstep(.9, 4.0, footprint);
float patina = smoothstep(-.47, .68, .74 * large + .26 * flecks);
float inner = 1. - smoothstep(161., 169., length(float2(P.y, P.z - 152.)));
float3 aged = Base * lerp(float3(.64, .68, .70), float3(1.09, 1.11, 1.12), patina);
aged *= 1. - .19 * inner;
return lerp(Base, aged, saturate(GatePatina));
