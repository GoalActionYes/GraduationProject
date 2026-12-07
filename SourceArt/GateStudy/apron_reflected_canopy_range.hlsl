// Separate reflected skylight from the silhouette without lighting the bank.
float reflectedGap = capturedLuma - localSky * .72;
float skyGap = smoothstep(.073, .33, capturedLuma);
skyGap *= lerp(.22, 1., smoothstep(.012, .18, reflectedGap));
float shadowDetail = 1. - smoothstep(.47, .96, captureRatio);
float nearestPools = (1. - smoothstep(1735., 1950., P.x)) * smoothstep(148., 240., P.y);
float contrastWeight = nearestPools * mirrorContribution * wetCenter
                     * smoothstep(.07, .39, BankDistance) * saturate(ApronCanopyRange);
reflectedCourt *= 1. - .60 * contrastWeight * shadowDetail;
reflectedCourt += float3(1., .99, .95) * (3.6 * contrastWeight * skyGap);
