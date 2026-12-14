const STAGES = ["submitted", "ai_verified", "assigned", "in_progress", "resolved", "closed"];

export function StatusTimeline({ currentStatus }: { currentStatus: string }) {
  return (
    <ol>
      {STAGES.map((s) => (
        <li key={s} style={{ fontWeight: s === currentStatus ? "bold" : "normal" }}>{s}</li>
      ))}
    </ol>
  );
}
