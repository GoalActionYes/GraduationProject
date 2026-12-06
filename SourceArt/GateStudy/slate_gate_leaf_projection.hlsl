float branchOcclusion = GateShade.x;
float gateRegion = GateShade.y;
float xBand = 1. - smoothstep(165., 330., abs(P.x - 2305. + P.y * .74));
float yBand = 1. - smoothstep(68., 206., abs(P.y + 21. - .21 * (P.x - 2240.)));
float apronLeafAmount = saturate(SlateGateLeafProjection) * gateRegion;
float centerRibbon = exp(-pow((P.y - 9.) / 67., 2.));
rainStrip *= (1. - apronLeafAmount * branchOcclusion * .79)
           * (1. - apronLeafAmount * xBand * centerRibbon * .48);
float openFilm = xBand * yBand * (.53 + .47 * Wet)
               * (1. - branchOcclusion * .95) * lerp(1., .25, centerRibbon);
rainStrip += float3(.90, .91, .85) * (openFilm * apronLeafAmount * SlateGateCrosslight);
