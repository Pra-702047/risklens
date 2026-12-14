// Renders severity-weighted incident density on top of MapView -- fed by GET /analytics/heatmap.
"use client";
export function HeatmapLayer({ points }: { points: { lat: number; lng: number; weight: number }[] }) {
  // TODO: integrate leaflet.heat or a canvas-based heat layer
  return null;
}
