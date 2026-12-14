export function StatusBadge({ status }: { status: string }) {
  return <span className="px-2 py-1 rounded text-xs bg-gray-200">{status}</span>;
}
