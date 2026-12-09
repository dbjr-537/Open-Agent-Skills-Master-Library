# Expansion batch 17 — Earth observation datasets, geospatial motion and geophysics

Deepens the Earth-system collection with mission-level dataset discovery and data-access routes.

## Dataset families
- **Gravity and mass redistribution:** GRACE/GRACE-FO time-variable gravity, terrestrial water storage, groundwater, ice mass and ocean processes. CSR portal offers Level-2 fields, mascons, total-variation solutions and documentation. Gravity products are model-dependent and spatially smoothed; inspect resolution, leakage and uncertainty.
- **Surface water and oceans:** SWOT Ka-band Radar Interferometer and nadir-altimeter products cover ocean surface height, inland-water extent/elevation, river width/slope/discharge and waves. Inspect version, processing level, coverage, latency, CRS and format.
- **Elevation, ice and vegetation:** ICESat-2/ATLAS photon-counting laser altimetry covers ice sheets, glaciers, sea ice, vegetation, clouds, oceans and land elevation. Compare SRTM/ASTER epochs, resolution, void handling, vertical datum and quality flags.
- **Land deformation and radar:** NASA/ISRO NISAR and NASA OPERA data families support surface-deformation, ecosystem-disturbance, ice and water mapping. Verify collection and provisional/validated status in Earthdata Search. Radar analysis requires orbit geometry, polarization, incidence angle, coherence, phase unwrapping and reference frames.
- **Magnetic and solid Earth:** geomagnetic observations, gravity, crustal deformation, seismic motion and surface displacement are distinct observables.

## Official portals
1. [NASA Earthdata Search](https://search.earthdata.nasa.gov/). Search/filter by keyword, time, area, topic, instrument, platform and format.
2. [NASA Earth Science Data](https://www.earthdata.nasa.gov/). Mission, discipline and access documentation.
3. [CSR GRACE/GRACE-FO Portal](https://www2.csr.utexas.edu/grace/). Gravity, mascon and supporting products; portal describes CSR RL06.3.
4. [NASA GRACE Mission and Datasets](https://sealevel.nasa.gov/missions/grace). Mission background and dataset links.
5. [SWOT User Handbook](https://earthdata.nasa.gov/s3fs-public/2024-06/D-109532_SWOT_UserHandbook_20240502.pdf). Product families and PO.DAAC/Earthdata distribution.
6. [SWOT collections in Earthdata Search](https://search.earthdata.nasa.gov/search?q=SWOT_%2A_2.0). Verify current version and coverage per collection.
7. [ICESat-2 Quick Look Products Fact Sheet](https://www.earthdata.nasa.gov/s3fs-public/2025-01/ICESat-2_revised_Oct2024.pdf). ATLAS products for ice, sea ice, vegetation and elevation.
8. [NASA Earthdata Access](https://access.earthdata.nasa.gov/). Collection metadata and granule access.
9. [NASA Earthdata Topics](https://www.earthdata.nasa.gov/topics). Topic navigation across Earth-system disciplines.

## Recommended subdirectories
Gravity/GRACE/GRACE-FO; Surface Water/SWOT/Rivers and Lakes; Oceans/Altimetry/Sea Surface; Elevation/SRTM/ASTER/Laser Altimetry; Cryosphere/ICESat-2; Radar/NISAR/OPERA/Surface Deformation; Geodesy/Datums/Reference Frames; Geomagnetism; Atmosphere/Weather; Land Cover/Ecosystems/Biomass.

## Data-ingestion checklist
Capture collection short name, DOI, version, provider/DAAC, URL, spatial/temporal coverage, cadence, processing level, latency, provisional/validated status, native format, CRS, vertical datum, units, quality flags, uncertainty, calibration, citation instructions, authentication and rights. For actual downloads, preserve checksum and acquisition timestamp.

## Import and rights status
Source and collection-discovery links only. No HDF5, netCDF, GeoTIFF, shapefile, raster, point-cloud or other raw granules copied. Access may require a free Earthdata Login. Check current collection metadata before automated downloads.