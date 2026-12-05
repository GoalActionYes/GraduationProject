float capturedLuma = dot(planarFineBlended, float3(.2126,.7152,.0722));
float localSky = dot(planarSoftBlended, float3(.2126,.7152,.0722));
float silhouette = smoothstep(.045,.46,capturedLuma / max(.025,localSky));
float branchShade = lerp(1.,lerp(.30,1.,silhouette),saturate(planarCoverage*1.65));
float depthRim = smoothstep(.10,.29,FilmDepth) * (1.-smoothstep(.33,.65,FilmDepth));
float edgeGrain = .75+.25*sin(P.x*.78+P.y*1.43+2.1*sin(P.x*.41-P.y*.36));
edgeGrain = lerp(edgeGrain,.75,smoothstep(.35,1.25,max(fwidth(P.x),fwidth(P.y))));
float edgeLight = smoothstep(.006,.09,capturedLuma) * depthRim * lerp(.21,1.,upperSky) * edgeGrain;
skylight *= lerp(1.,branchShade,saturate(ApronFilamentShade));
float3 tracedSky = float3(.80,.91,1.) * (edgeLight * ApronFilmEdgeLight)
                 * smoothstep(.065,.46,planarCoverage);
