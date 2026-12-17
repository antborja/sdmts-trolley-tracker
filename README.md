# SDMTS Trolley Tracker Board (San Diego Metropolitan Transit System)

The SDMTS Trolley Tracker Board is an in-progress PCB design that tracks the status of each station on a given line in the MTS trolley lines. Each station will have a dedicated LED that illuminates when a train has arrived at that station. The board will operate using live data from the OneBusAway RESTful API that the MTS uses to provide real time locations. 

## Quick Overview

* **Author:** A. Borja
* **Start Date:** December 10, 2026
* **Software:** Altium Designer, KiCad, VS Code, Git
* **Languages:** Python, Arduino
* **Data Formats:** Protobuf, JSON

### Objective

The objective is to create a PCB board that connects to the OneBusAway RESTful API, runs computations to determine the proximity of each trolley to nearby stations, and illuminates a station's LED (located on the board) once a trolley is within a 100m radius of the station.

## I. The API

The MTS uses the OneBusAway RESTful API ([documentation](https://www.sdmts.com/business-center/app-developers/real-time-data)) which distributes GTFS Realtime information. Although there are two endpoints for information, this project primarily uses the GTFS Realtime endpoint for vehicle locations. 

