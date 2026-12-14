// Leaflet wrapper -- used by complaint detail, officer navigation, and admin live map.
"use client";
import { MapContainer, TileLayer, Marker } from "react-leaflet";

export function MapView({ lat, lng }: { lat: number; lng: number }) {
  return (
    <MapContainer center={[lat, lng]} zoom={15} style={{ height: 300 }}>
      <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
      <Marker position={[lat, lng]} />
    </MapContainer>
  );
}
