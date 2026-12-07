// Use the real basin depth and distance to reduce the surface layer near shore.
float shallow = 1. - smoothstep(.42, .91, saturate(Depth));
float nearBank = 1. - smoothstep(.18, .86, saturate(BankDistance));
float bankFeather = 1. - saturate(ApronEdgeClarity) * shallow * lerp(.27, 1., nearBank) * .83;
