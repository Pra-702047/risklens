"use client";
import { useEffect, useState } from "react";
import { apiClient } from "@/lib/api-client";
import { Incident } from "@/types";

export function useIncidents(status?: string, priority?: string) {
  const [incidents, setIncidents] = useState<Incident[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const params = new URLSearchParams();
    if (status) params.append("status", status);
    if (priority) params.append("priority", priority);
    apiClient(`/incidents?${params}`).then(setIncidents).finally(() => setLoading(false));
  }, [status, priority]);

  return { incidents, loading };
}
