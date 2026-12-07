float slabTone = saturate((SlateVertex.r-.77)/.23);
float slabEdge = smoothstep(.12,.82,SlateVertex.b);
float2 axis = float2(P.x*.91+P.y*.42,P.y*.91-P.x*.42);
float slateLine = .5+.27*sin(axis.x*.19+sin(axis.y*.085))+.23*cos(axis.y*.15-axis.x*.061);
float patchField = .49*patch+.34*slateLine+.17*slabTone;
float wetIslands = smoothstep(.49,.78,patchField);
float chip = smoothstep(.52,.85,fine*.65+patch*.21+slabTone*.14);
float2 faceFoot = (ray-opening).yz*float2(1.28,1.13);
float facet = exp(-14.*dot(faceFoot,faceFoot));
float2 apertureFoot = (flatRay-opening).yz*float2(.98,.73);
float sheet = exp(-3.8*dot(apertureFoot,apertureFoot));
float litSpan = exp(-pow((P.y-19.+27.*sin(P.x*.016))/137.,2.));
float wetBody = slabEdge*nearApron*litSpan*(.3+.7*Wet)*sheet;
float hottest = pow(smoothstep(.34,.86,chip*.62+wetIslands*.38),2.);
float shimmer = wetBody*(wetIslands*facet) * (.22+chip*1.64+SlatePatchAccent*hottest);
float3 pooledSpark = float3(.89,.90,.85)*shimmer*(SlateRunoffStrength*.91);

// A thin film sits on slab faces between the discrete specular peaks.
float filmCenter = 27. + 21. * sin(P.x * .014);
float filmSpan = exp(-pow((P.y - filmCenter) / 91., 2.));
float filmNear = 1. - smoothstep(1780., 2160., P.x);
float filmTexture = smoothstep(.19, .84, patch * .60 + fine * .40);
float filmWeight = filmNear * filmSpan * slabEdge * sheet
                 * lerp(.27, 1., filmTexture) * lerp(.28, 1., Wet);
float foregroundFilm = saturate(SlateForegroundFilm);
pooledSpark *= 1. - .17 * foregroundFilm * filmNear;
pooledSpark += float3(.91, .90, .84) * (filmWeight * foregroundFilm * 1.15);
// A connected wet film carries the broad skylight between the sharper glints.
// The secondary shoulder opens farther down the path and keeps the near route legible.
float continuity = saturate(SlateFilmContinuity);
float approach = smoothstep(1530., 1715., P.x) * (1. - smoothstep(1930., 2140., P.x));
float filmCross = P.y - (26. + 17. * sin(P.x * .012));
float wetSpine = exp(-pow(filmCross / 76., 2.));
float leftShoulder = exp(-pow((filmCross + 97. + 27. * sin(P.x * .019)) / 58., 2.));
float filterGrain = lerp(fine, .5, smoothstep(.48, 2.2, max(fwidth(P.x), fwidth(P.y))));
float joinedFilm = wetSpine * (.18 + .54 * approach) + 1.38 * approach * leftShoulder;
float coverage = smoothstep(.24, .72, patch * .57 + filterGrain * .43);
float connectedWet = filmNear * joinedFilm * slabEdge * sqrt(sheet)
                   * lerp(.42, 1., coverage) * lerp(.42, 1., Wet);
pooledSpark *= 1. - continuity * filmNear * (.09 + .40 * chip);
pooledSpark += float3(.93, .91, .85) * (connectedWet * continuity * 3.25);
// Break the narrow reflected opening into sub-centimetre facets on the wet stone.
float fineSheen = clamp(SlateFineSheen, 0., 2.);
float2 micro = float2(P.x*.87+P.y*.49, P.y*.87-P.x*.49);
float speckle = .5 + .28*sin(micro.x*6.7+sin(micro.y*8.2))
                    + .22*cos(micro.y*7.1+micro.x*3.8);
float screenFoot = max(fwidth(micro.x), fwidth(micro.y));
speckle = lerp(speckle, .5, smoothstep(.15, .52, screenFoot));
float narrowOpening = exp(-pow((filmCross - 7.*sin(P.x*.027)) / 26., 2.));
float thinFilm = smoothstep(1450., 1555., P.x);
float fineFilm = filmNear * thinFilm * narrowOpening * slabEdge * sheet * lerp(.22,1.,Wet);
float grainSheen = lerp(.38, 1.35, speckle) * lerp(.31, 1., coverage);
// Read the same mineral grain as the normal and base color under broad rain light.
float mineralStrength = saturate(SlateMineralRelief) * (1. - smoothstep(1800., 2280., P.x));
float2 mineralSlope = (SlateMineralScan.rg - 128. / 255.) * 2.;
float2 slopeToLight = normalize(float2(.58, -.31) + (ray - flatRay).xy);
float facetResponse = clamp(dot(mineralSlope, slopeToLight) * 3.1, -.75, 1.4);
float pores = (SlateMineralScan.b - 128. / 255.) * 2.;
float mineralSheen = clamp(.83 + facetResponse + .42 * pores, .16, 2.2);
grainSheen = lerp(grainSheen, mineralSheen * lerp(.65, 1.16, coverage), mineralStrength);
pooledSpark *= lerp(1., mineralSheen, .43 * mineralStrength);
pooledSpark *= 1. - saturate(fineSheen) * filmNear * narrowOpening * (.16 + .49 * chip);
pooledSpark += float3(.94,.92,.86) * (fineSheen * fineFilm * grainSheen * 8.3);
rainStrip = lerp(rainStrip,.48*rainStrip+pooledSpark,saturate(SlatePatchGlints));
