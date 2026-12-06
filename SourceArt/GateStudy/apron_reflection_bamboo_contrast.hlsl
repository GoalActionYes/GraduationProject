// Bring back the bright gaps between stems without lifting the shallow rim.
float skyBetweenStems = smoothstep(.025, .28, capturedLuma - .58 * localSky);
float wetCenter = smoothstep(.05, .39, FilmDepth);
float eastView = smoothstep(.045, .32, R.y);
float skyGapEnergy = skyBetweenStems * wetCenter * mirrorContribution
                   * eastView * max(0., ApronBambooContrast);
float3 reflectedCourt = softened + skylight + tracedSky + capturedSky
                      + skyColor * (skyGapEnergy / (1. + .30 * skyGapEnergy));
