# Georgia USGS Streamflow Data & Explorer

**Evaristo Critical Zone Hydrology Lab**

Complete daily discharge (streamflow) record for every USGS gaging station in
Georgia — plus the border-strip gages on shared rivers (St Marys, Suwannee,
Apalachicola, Ochlockonee, Withlacoochee, Alapaha...) that USGS files under
Florida, including those just downstream of the state line — with an
interactive offline viewer. To publish the viewer on the web
with automatic daily updates from USGS, see **[PUBLISHING.md](PUBLISHING.md)**.

**Source:** USGS Water Data APIs (`api.waterdata.usgs.gov`), daily values of
parameter code **00060** (discharge) and, at tidal stations, **72137**
(tide-filtered discharge), in cubic feet per second, updated nightly.

## Contents

| Path | What it is |
|---|---|
| `ga_streamflow_explorer.html` | **Interactive viewer** — open directly in any browser (double-click; no server needed). Keep the `data/` folder next to it. |
| `data/csv/USGS_<site>.csv` | Daily values per station, long format: `site_no, date, stat_cd, discharge_cfs, qualifiers, method_id, method_desc, parm_cd` (`parm_cd` 00060 = discharge, 72137 = tide-filtered discharge; qualifiers: `A`=approved, `P`=provisional, `e`=estimated; `method_id` is the USGS time-series id). 607 files, ~6.3 M rows. |
| `data/sites_metadata.csv` | One row per station: name, coordinates, county, HUC, drainage area, altitude, period of record, record counts, stat codes, provisional/estimated counts. |
| `data/raw/ga_sites_expanded.rdb`, `fl_border_sites_expanded.rdb` | Station metadata from the USGS Water Data APIs, in the legacy NWIS RDB column layout. |
| `data/raw/series.json` | The daily time series included (id, statistic, period of record, label). |
| `data/state/sync_state.json` | Nightly update watermark and reconcile position. |
| `data/sites_index.js`, `data/sites/` | Compact data files used by the viewer. |
| `download_ga_discharge.py`, `waterdata.py` | Scripts that update the data from the USGS Water Data APIs. |
| `build_viewer_data.py` | Script that rebuilds the viewer data files from the CSVs. |

## Dataset summary

- **607** gaging stations: every Georgia station plus the Georgia-Florida
  border strip (streams, tidal streams, lake outlets)
- **~6.3 million** daily discharge values, **1883-10-01** to the present
- Statistic codes: daily **mean** (00003) at most stations; tidal high/low and
  max/min statistics (00001/00002/00021–00024) at the coastal Savannah-area
  stations where a daily mean is not published
- **Tide-filtered** daily mean discharge (parameter 72137) at the tidal
  Jacksonville-area stations in the border strip, offered alongside the daily
  mean in the viewer's series menu: where the tide reverses the current, it is
  the meaningful measure of net flow
- Tidal stations include negative discharges (flow reversal on flood tide)

## Viewer features

- Search box + sortable station list (number, name, record length, drainage
  area, recency) and a clickable Georgia map
- Full-period hydrograph with drag-to-zoom overview strip, range presets,
  linear/log scale, crosshair readout (mouse or arrow keys)
- Summary tiles, seasonal (monthly) flow regime, flow duration curve, and
  annual water-year means — all recomputed for the selected date range
- Data tables (annual / monthly / flow percentiles) and light/dark themes
- Deep links: `ga_streamflow_explorer.html#site=02336000`

## Refreshing the data

```
python download_ga_discharge.py   # applies everything USGS changed since the last run
python build_viewer_data.py       # rebuilds the viewer data files
```

The included GitHub Actions workflow (`.github/workflows/update-data.yml`) runs
these automatically every day — see [PUBLISHING.md](PUBLISHING.md).

**Multi-method sites:** a few stations report the same statistic through more
than one measurement method (e.g. "[Generation]" vs "[Generation + Bypass]").
The CSVs keep every method, labeled by `method_id`/`method_desc`; the viewer
plots one canonical series per statistic — the most complete method's record,
gap-filled from the others.

## Data source and update method

Data come from the USGS Water Data APIs (`api.waterdata.usgs.gov/ogcapi/v1`),
which replaced the legacy WaterServices (decommissioned 2027-02-22). The full
record of every station is kept in the nightly `dataset` release; each night's
run applies only what USGS added or changed since the previous run (new days,
approvals and revisions of any age, withdrawn values) and re-reads a rolling
slice of stations in full, so every record is re-verified against USGS about
every two months. See `waterdata.py`.

The legacy WaterServices served about 11,800 values that the new APIs do
not (mostly approved history before a series' current period of record).
They are kept, marked by a legacy `method_id` rather than a USGS time-series id,
and the final WaterServices-era archive is preserved unchanged as the
`legacy-final` release.

**Note:** recent values are provisional and subject to revision by USGS.
Cite as: U.S. Geological Survey, National Water Information System, accessed
via the USGS Water Data APIs.
