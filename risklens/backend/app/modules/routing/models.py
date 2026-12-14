"""
Departments, Zones, Wards -- Firestore collections `departments`, `zones`, `wards`.
Zone/ward boundaries are stored as GeoJSON polygons (a plain dict field)
instead of a PostGIS Geometry column; point-in-polygon checks are done
in services/geo_service.py using shapely at query time.
"""
from pydantic import BaseModel
from typing import Optional, Any


class DepartmentDoc(BaseModel):
    id: str
    name: str                    # e.g. "Traffic Police", "NMC"
    jurisdiction_type: str       # traffic_police | nmc | sanitation | water_department


class ZoneDoc(BaseModel):
    id: str
    name: str                    # e.g. "NMC Zone 4 - Dharampeth"
    boundary_geojson: Optional[Any] = None   # GeoJSON Polygon


class WardDoc(BaseModel):
    id: str
    zone_id: str
    name: str
    boundary_geojson: Optional[Any] = None   # GeoJSON Polygon
