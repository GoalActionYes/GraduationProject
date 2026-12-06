// Bring back the bright gaps between stems without lifting the shallow rim.
float skyBetweenStems = smoothstep(.025, .28, capturedLuma - .58 * localSky);
float wetCenter = smoothstep(.05, .39, FilmDepth);
float eastView = smoothstep(.045, .32, R.y);
float skyGapEnergy = skyBetweenStems * wetCenter * mirrorContribution
                   * eastView * max(0., ApronBambooContrast);
// Increase the contrast of the existing reflected opening, limited to the wet pockets.
float nearPockets = smoothstep(1445., 1510., P.x) * (1. - smoothstep(1825., 2040., P.x));
float captureRatio = capturedLuma / max(.028, localSky);
float brightWindow = smoothstep(.095, .39, capturedLuma) * smoothstep(.76, 1.16, captureRatio);
float puddleWindow = nearPockets * wetCenter * mirrorContribution * brightWindow;
float openingEnergy = max(0., ApronPuddleAperture) * puddleWindow;
float3 reflectedCourt = softened + skylight + tracedSky + capturedSky
                      + skyColor * (skyGapEnergy / (1. + .30 * skyGapEnergy))
                      + skyColor * (openingEnergy / (1. + .12 * openingEnergy));
