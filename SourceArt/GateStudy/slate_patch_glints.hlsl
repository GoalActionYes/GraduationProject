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
rainStrip = lerp(rainStrip,.48*rainStrip+pooledSpark,saturate(SlatePatchGlints));
