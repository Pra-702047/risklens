// Shows the AI's category/severity + explainability breakdown before final submit.
export function ClassificationPreview({ category, confidence, severityBreakdown }: {
  category: string; confidence: number; severityBreakdown: Record<string, number>;
}) {
  return (
    <div>
      <p>Category: {category} ({Math.round(confidence * 100)}% confidence)</p>
      <ul>
        {Object.entries(severityBreakdown).map(([k, v]) => <li key={k}>{k}: +{v}</li>)}
      </ul>
    </div>
  );
}
