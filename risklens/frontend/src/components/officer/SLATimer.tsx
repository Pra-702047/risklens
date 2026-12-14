"use client";
import { useSLATimer } from "@/hooks/useSLATimer";

export function SLATimer({ deadline }: { deadline: string }) {
  const remaining = useSLATimer(deadline);
  return <span>{remaining}</span>;
}
