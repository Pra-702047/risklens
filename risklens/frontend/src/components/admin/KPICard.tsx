export function KPICard({ label, value }: { label: string; value: string | number }) {
  return (
    <div className="p-4 border rounded">
      <p className="text-sm text-gray-500">{label}</p>
      <p className="text-2xl font-bold">{value}</p>
    </div>
  );
}
