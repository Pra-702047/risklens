// Shared TS types mirroring backend Pydantic schemas (see backend/app/modules/*/schemas.py).
export interface Complaint {
  id: string;
  ticket_id: string;
  category: string | null;
  subcategory: string | null;
  status: string;
  ai_confidence: number | null;
  lat: number;
  lng: number;
  created_at: string;
  evidence: Evidence[];
}

export interface Evidence {
  id: string;
  type: "photo" | "video" | "audio";
  file_url: string;
}

export interface Incident {
  id: string;
  severity: "P0" | "P1" | "P2" | "P3";
  status: string;
  lat: number;
  lng: number;
  department_id: string | null;
}
