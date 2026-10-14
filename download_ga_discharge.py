"""
Update all USGS daily discharge (parameter 00060) for Georgia and the
Georgia-Florida border strip from
the USGS Water Data APIs (api.waterdata.usgs.gov/ogcapi/v1).

The full record of every station lives in the repository's nightly dataset
archive; each run applies only what USGS added or changed since the previous
run (see waterdata.py). Outputs:

  data/csv/USGS_<site>.csv         long-format CSV: site_no, date, stat_cd,
                                   discharge_cfs, qualifiers, method_id, method_desc,
                                   parm_cd (00060 discharge; 72137 tide-filtered)
  data/raw/ga_sites_expanded.rdb
  data/raw/fl_border_sites_expanded.rdb  site metadata (legacy RDB column layout)
  data/raw/series.json             in-scope daily series (method_id = time series id)
  data/state/sync_state.json       sync watermark and reconcile position
"""

import os

import waterdata

ROOT = os.path.dirname(os.path.abspath(__file__))
STATE_FIPS = "13"
# Georgia-Florida border strip (west,south,east,north). Shared border rivers
# (St Marys, Suwannee, Apalachicola, Ochlockonee, Withlacoochee, Alapaha...)
# have gages that USGS files under Florida even where the stream IS the state
# line - e.g. 02228500 St Marys at Moniac - plus near-border downstream gages.
BORDER_BBOX = "-85.30,30.20,-81.40,31.00"
# Daily discharge (00060) and, at tidal stations, tide-filtered discharge
# (72137) - the meaningful net flow where tides reverse the current.
PARAMETERS = ["00060", "72137"]
USER_AGENT = "GA-discharge-research/2.0 (+https://github.com/j-evaristo/ga-streamflow; contact: evaristo@uga.edu)"
OBSOLETE = ["ga_series_catalog.rdb", "fl_border_series_catalog.rdb"]   # legacy WaterServices files no longer produced


def main():
    pipeline = waterdata.Pipeline(
        ROOT, "streamflow", STATE_FIPS, PARAMETERS, USER_AGENT,
        rdb_files={"ga_sites_expanded.rdb": "state",
                   "fl_border_sites_expanded.rdb": "extra"},
        extra_bbox=BORDER_BBOX,
        reconcile_bins=3)
    pipeline.run()
    for name in OBSOLETE:
        path = os.path.join(ROOT, "data", "raw", name)
        if os.path.exists(path):
            os.remove(path)


if __name__ == "__main__":
    main()
