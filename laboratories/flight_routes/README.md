# Flight routes and chapter laboratories

[Project home](../../README.md) · [Book contents](../../book/outline.md) · [Laboratory index](../README.md) · [Data guide](../../book/data/README.md)

Python standard-library implementations use historical route fixtures and explicitly synthetic or schematic models. See the [chapter acceptance register](BOOK-R06.md) for method-specific evidence and assumptions.

| Chapter | Implementation | Tests |
| :--- | :--- | :--- |
| 1–4 | [Route graphs and centrality](route_labs.py) | [Route tests](test_route_labs.py) |
| 5–7 | [Weighted graphs, null models and communities](weighted_null_labs.py) | [Weighted/null tests](test_weighted_null_labs.py) |
| 8 | [Spatial and temporal networks](spatial_temporal_labs.py) | [Spatial/temporal tests](test_spatial_temporal_labs.py) |
| 9 | [Optimization](optimization_labs.py) | [Optimization tests](test_optimization_labs.py) |
| 10 | [Multilayer models](multilayer_labs.py) | [Multilayer tests](test_multilayer_labs.py) |
| Data ingestion | [Enriched route importer](enriched.py) | [Schema tests](test_enriched.py) |

Chapter 2 also uses the [communication-graph reachability study](../communication_graphs/CG-04.md).

## Run the exercises

From the repository root:

```sh
python laboratories/flight_routes/route_labs.py core7
python laboratories/flight_routes/route_labs.py regional17
python laboratories/flight_routes/weighted_null_labs.py --seed 20261130 --replicates 20
python laboratories/flight_routes/spatial_temporal_labs.py
python laboratories/flight_routes/optimization_labs.py
cd laboratories/flight_routes
python -m unittest -v test_enriched test_route_labs test_weighted_null_labs test_spatial_temporal_labs test_optimization_labs test_multilayer_labs
```

The combined regression recorded in [BOOK-R06](BOOK-R06.md) passed 43 tests in 1.880 seconds on November 30, 2026. This is a historical local run, not current-head CI or empirical validation.

## Data and further work

[Worldwide route analyzer](analyze.py) · [Execution register](CODEX-HANDOFF.md) · [Longitudinal passenger economics design](FR13-longitudinal-economics.md)

The complete enriched route dataset is not available; the supplied export was rejected. FAA flight-level fuel access is unverified and BTS fuel aggregates are not flight-level costs. FR12–FR13 remain separate acquisition and modeling tasks.
