import { PRIORITY_COLORS } from "@/lib/constants";

export function PriorityBadge({ priority }: { priority: string }) {
  const color = PRIORITY_COLORS[priority] || "#999";
  return <span style={{ backgroundColor: color }} className="px-2 py-1 rounded text-xs text-white">{priority}</span>;
}
