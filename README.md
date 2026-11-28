# groene-route
Fietstochten uitstippelen.

Web-app die een fietsroute berekent tussen twee punten, met voorkeur voor knooppunten,
fietspaden en autoluwe wegen (instelbaar in %), een maximale helling en afdaling, en wind
en neerslag langs de route.

- `index.html`: de app (dit bestand wordt door GitHub Pages getoond)
- `bron/groen.brf`: routeprofiel voor BRouter
- `bron/app.src.html`: broncode van de app
- `bron/build.py`: bouwt `index.html` uit de twee bestanden hierboven

Diensten: BRouter (routes), Open-Meteo (weer), Nominatim (adressen), OpenStreetMap, CyclOSM,
OpenTopoMap en Waymarked Trails (kaarten).

Externe bibliotheek in `lib/`: leaflet-rotate 0.2.8 (Raruto, GPL-3.0, licentie in `lib/leaflet-rotate-LICENSE.txt`),
gebruikt om de kaart mee te laten draaien met de rijrichting tijdens "Volg mij".
