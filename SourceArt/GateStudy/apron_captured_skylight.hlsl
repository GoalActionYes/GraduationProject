// Retain the canopy silhouettes in the bright portion of the planar capture.
float skyValue = smoothstep(.045, .47, capturedLuma);
float waterInterior = smoothstep(.03, .37, FilmDepth);
float mirrorContribution = smoothstep(.08, .61, planarCoverage);
float capturedSkyPower = skyValue * waterInterior * mirrorContribution
                       * smoothstep(.095, .38, R.y) * ApronCapturedSkylight;
float3 skyColor = lerp(float3(.96, .98, 1.), planarFineBlended, .25);
float3 capturedSky = skyColor * (capturedSkyPower / (1. + .22 * capturedSkyPower));
skylight *= 1. - .46 * mirrorContribution * saturate(ApronCapturedSkylight);
