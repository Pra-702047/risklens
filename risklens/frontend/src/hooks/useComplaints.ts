"use client";
import { useEffect, useState } from "react";
import { apiClient } from "@/lib/api-client";
import { Complaint } from "@/types";

export function useComplaints() {
  const [complaints, setComplaints] = useState<Complaint[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    apiClient("/complaints").then(setComplaints).finally(() => setLoading(false));
  }, []);

  return { complaints, loading };
}
