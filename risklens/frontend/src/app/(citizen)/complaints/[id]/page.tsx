// Status timeline + map for a single complaint.
export default function ComplaintDetail({ params }: { params: { id: string } }) {
  return <div>Complaint Detail: {params.id}</div>;
}
