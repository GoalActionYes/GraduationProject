float branchOcclusion = GateShade.x;
float gateRegion = GateShade.y;
float across = P.x - 2245. - .58 * (P.y - 15.);
float xBand = 1. - smoothstep(92., 255., abs(across));
float yBand = 1. - smoothstep(110., 236., abs(P.y + 33.));
float apronLeafAmount = saturate(SlateGateLeafProjection) * gateRegion;
float centerRibbon = exp(-pow((P.y - 9.) / 67., 2.));
rainStrip *= (1. - apronLeafAmount * branchOcclusion * .79)
           * (1. - apronLeafAmount * xBand * centerRibbon * .48);
float openFilm = xBand * yBand * lerp(.42, 1., Wet)
               * (1. - branchOcclusion * .95) * lerp(1., .42, centerRibbon);
float mottling = lerp(.52, 1., smoothstep(.22, .77, grain));
rainStrip += float3(.96, .91, .80) * (openFilm * apronLeafAmount * SlateGateCrosslight * mottling);
