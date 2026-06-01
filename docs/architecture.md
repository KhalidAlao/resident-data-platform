# Architecture

This project uses a simple medallion pattern.

## Bronze
Raw data lands from multiple source formats:
- CSV files
- JSON files
- reference lookup tables

## Silver
Data is cleaned and standardised:
- duplicate handling
- invalid value filtering
- date parsing
- lookup enrichment

## Gold
Aggregated reporting tables:
- daily request summary
- service performance metrics
- trend-ready outputs for BI tools

## Azure mapping
- **Azure Data Factory**: orchestration and scheduling
- **Databricks**: transformation and validation
- **Synapse Analytics**: reporting tables and SQL layer
- **Blob Storage / ADLS**: source and staged data
