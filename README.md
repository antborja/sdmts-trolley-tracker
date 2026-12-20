# SDMTS Trolley Tracker Board (San Diego Metropolitan Transit System)

The SDMTS Trolley Tracker Board is an in-progress PCB design that tracks the status of each station on a given line in the MTS trolley lines. Each station will have a dedicated LED that illuminates when a train has arrived at that station. The board will operate using live data from the OneBusAway RESTful API that the MTS uses to provide real time locations. 

## Quick Overview

* **Author:** A. Borja
* **Start Date:** December 10, 2026
* **Software:** Altium Designer, KiCad, VS Code, Git
* **Languages:** Python, Arduino
* **Data Formats:** Protobuf, JSON

### Objective

The objective is to create a PCB that connects to the OneBusAway RESTful API, runs computations to determine the proximity of each trolley to nearby stations, and illuminates a station's LED (located on the board) once a trolley is within a 200 meter radius of the station.

## I. The Live Data (Python)

<img width="918" height="205" alt="image" src="https://github.com/user-attachments/assets/840cdcab-8135-455c-b8b9-f723b1db14a2" />

The MTS uses the OneBusAway RESTful API ([documentation](https://www.sdmts.com/business-center/app-developers/real-time-data)) which distributes GTFS Realtime information. Although there are two endpoints for information, this project primarily uses the GTFS Realtime endpoint for vehicle locations. Additionally, there is static information which is used as a reference for routes, trip IDs, stop IDs, and stop coordinates.

### a. The Trolley Entities (Live Positions)

Each vehicle in the MTS agency is organized into "entities" using Protobuf in the following format:

```
entity {
  id: "123"
  vehicle {
    trip {
      trip_id: "12345678"
      route_id: "123"
    }
    position {
      latitude: 34.14139141422828 
      longitude: -118.34978965429775
    }
    timestamp: 1797478471
    vehicle {
      id: "123"
    }
  }
}
```

For the purposes of the trolley tracker, the most important data is the 'trip_id', 'route_id', 'latitude', and 'longitude':

* Each route ID is a known MTS route (e.g. Blue, Green, Orange, etc). 
* Each trip ID is a *unique* journey for a trolley along a certain route. According to the MTS website, a trip is defined as "a sequence of stops on a route served sequentially from the starting terminal to the end terminal."
* Each trolley has a latitude and longitude, which can be compared to the static CSVs which has the coordinates of each stop

Conveniently, each trip ID has all the stops that the trolley will eventually travel to. Thus, instead of finding which station is closest out of *every* station, the program only needs to search through all the stations assigned to that unique trip.

Inconveniently, the API is inconsistent in updating the positions of each trolley. In other words, it is possible for a trolley to "pass" a station, even if the program fetches every 10 seconds. This is the most apparent bottleneck of handling data using the GTFS Realtime endpoint. 
Using the OneBusAway endpoint requires individually fetching data for each trolley, which is why, as far as I know (A. Borja), the GTFS realtime endpoint is still faster.

### b. Mapping the Trolleys

The program iterates through each trolley entity, finds the closest station, and creates a dictionary which contains every station that currently has a trolley at its location. As of 12/16/2026, this is the extent of how the program handles live data.

### c. Moving Forward

The program should be hosted on a server, which will send data in JSON format to an ESP32. The data should give instructions to turn an LED on or off.

## II. The PCB (KiCad and Arduino)

The PCB is only a schematic as of 12/16/2026, since additional information is needed about the power rating for each component.

### a. The Components
* 1 x ESP32-S3 Mini Dev Module (microcontroller with WiFi capabilities)
* 1 x SN74AHCT125N (quadruple bus buffer / level-shifter)
* 140 x WS2812b-5050s (individually addressable, 4-pin RGB LEDs)

The ESP32 is the most popular choice for LED projects such as this one. It operates on a 5V power supply, can use GET to retrieve data via WiFi, and has the logical capabilities to turn on plenty of LEDs. The WS2812b LEDs, though, operate on VDD=5V (on average), and draw 0.7*VDD (3.5V for VDD=5V). The ESP32 GPIOs can only operate on 3.3V logic, thus the SN74AHCT125N shifts the 3.3V up to 5V.

### b. The Schematic



### c. The PCB Layout and Design

### c. The ESP32


