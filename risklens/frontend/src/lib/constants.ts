export const CATEGORIES = [
  "accident", "traffic_jam", "rash_driving", "illegal_parking",
  "road_damage", "waterlogging", "streetlight", "encroachment",
  "garbage", "water_leakage", "other",
] as const;

export const PRIORITY_COLORS: Record<string, string> = {
  P0: "#dc2626", // red
  P1: "#ea580c", // orange
  P2: "#ca8a04", // yellow
  P3: "#16a34a", // green
};
