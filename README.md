# Real-Time E-Commerce Analytics Platform

An end-to-end Big Data platform for real-time e-commerce event processing, distributed caching, data analytics and visualization.

## Overview

This project simulates an e-commerce platform where customer orders are generated and processed in real time.

The system combines streaming, distributed processing, caching and historical analytics.

## Architecture

```text
                         ┌─────────────────────┐
                         │      FastAPI        │
                         │    REST API         │
                         └──────────┬──────────┘
                                    │
                              Order Events
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │       Kafka         │
                         │   orders topic      │
                         └──────────┬──────────┘
                                    │
                       ┌────────────┴────────────┐
                       │                         │
                       ▼                         ▼
              ┌─────────────────┐      ┌─────────────────┐
              │     PySpark     │      │  Redis Cluster  │
              │    Processing   │      │ Cache / Metrics │
              └────────┬────────┘      └─────────────────┘
                       │
                       ▼
              ┌─────────────────┐
              │   PostgreSQL    │
              │ Historical Data │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │    Streamlit    │
              │    Dashboard    │
              └─────────────────┘
