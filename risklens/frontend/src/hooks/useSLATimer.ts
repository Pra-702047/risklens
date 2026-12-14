"use client";
import { useEffect, useState } from "react";

export function useSLATimer(deadline: string): string {
  const [remaining, setRemaining] = useState("");

  useEffect(() => {
    const interval = setInterval(() => {
      const diff = new Date(deadline).getTime() - Date.now();
      if (diff <= 0) {
        setRemaining("SLA breached");
        return;
      }
      const hours = Math.floor(diff / 3600000);
      const minutes = Math.floor((diff % 3600000) / 60000);
      setRemaining(`${hours}h ${minutes}m remaining`);
    }, 1000);
    return () => clearInterval(interval);
  }, [deadline]);

  return remaining;
}
