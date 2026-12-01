# PUB-01 acquisition evidence

CDC NHAMCS ed2022.zip is listed at 1,666,841 bytes on the public FTP directory. The attempted container download returned curl exit 6 (could not resolve host ftp.cdc.gov). No bytes or checksum obtained. NHCS 2022 ED R/SAS/Stata archives and codebook are listed at the CDC Stacks record. FAF6 state and regional archives are listed in ROSA P; weights are thousands of tons and values millions of constant 2022 dollars. Neither archive has been downloaded. See public-download-manifest.json for URLs and states.

Five source labels were inspected in the NEMSIS 3.5.0 public eTimes HTML documentation and mapped to teaching timestamp fields in public-schema/ems-times-3.5.0.tsv. This is an original field crosswalk, not a complete XSD or 3.5.1 verification. Relative time conversion and fictional identifiers are teaching extensions, not source fields. No patient records, operational locations, routes or communications data acquired. Do not infer patient outcomes from timestamps.

Next: use a network-enabled authorized checkout to fetch public archive bytes, inspect archive members and terms, compute SHA-256, obtain matching codebooks, and record row counts. Continue only after versioned schema inspection. No restricted dataset requests.
