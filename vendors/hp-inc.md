# HP Inc

**Shipping in part.** At least one generally available product has a PQC feature. Detection tooling does not count.

Category: PCs and printers. Scope: PCs and printers.

Last checked December 3, 2026. Vendors change PQC support often, so the vendor's own documentation wins over this page. Generated from [data/vendors/hp-inc.csv](../data/vendors/hp-inc.csv); questions still open for the vendor are in [GAPS.md](../GAPS.md).

## Available now

### HP business PCs

- **Firmware signing · LMS**. On by default. FIPS behavior not stated. Hybrid with a classical algorithm. How to get it: new hardware needed.
  What to do: Requires a business PC with HP's 5th generation Endpoint Security Controller; nothing to configure.
  Vendor's wording: RSA plus LMS signatures
  Notes: Firmware verified with RSA plus LMS signatures, always on. Firmware integrity only, not network encryption.
  [Source, vendor announcement](https://www.hp.com/us-en/newsroom/blogs/2024/hp-launches-business-pc-to-protect-against-quantum-computer-hacks.html)

### LaserJet Enterprise

- **Firmware signing**. Models: 5000 series; 6000 series. Default not stated. FIPS behavior not stated. Hybrid not stated. How to get it: not stated.
  What to do: Ask HP which firmware version adds it on your LaserJet Enterprise model.
  Vendor's wording: quantum-resistant firmware protection
  Notes: Firmware integrity only, not network encryption.
  [Source, vendor announcement](https://www.hp.com/us-en/newsroom/press-releases/2026/laserjet-portfolio-with-resistant-security-and-faster-digitization.html)
- **Firmware signing**. Models: 8000 series. Opt-in: has to be turned on. FIPS behavior not stated. Hybrid not stated. How to get it: not stated.
  What to do: Turn the protection on; HP says the 8000 series needs a configuration step.
  Vendor's wording: quantum-resistant firmware protection
  Notes: Needs a configuration step. Firmware integrity only, not network encryption.
  [Source, vendor announcement](https://www.hp.com/us-en/newsroom/press-releases/2026/laserjet-portfolio-with-resistant-security-and-faster-digitization.html)

## Can't be upgraded

- **HP business PCs**: Firmware signing needs this hardware; installed older hardware will not get it. Requires a business PC with HP's 5th generation Endpoint Security Controller; nothing to configure. [Source, vendor announcement](https://www.hp.com/us-en/newsroom/blogs/2024/hp-launches-business-pc-to-protect-against-quantum-computer-hacks.html)
