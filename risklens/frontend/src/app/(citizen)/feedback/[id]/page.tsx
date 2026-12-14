// Post-resolution feedback form.
export default function Feedback({ params }: { params: { id: string } }) {
  return <div>Feedback for: {params.id}</div>;
}
