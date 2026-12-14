// Photo/video/audio evidence capture + upload -- posts to backend, which stores via Firebase Storage.
"use client";
import { useState } from "react";

export function EvidenceUploader({ onUploaded }: { onUploaded: (url: string) => void }) {
  const [uploading, setUploading] = useState(false);
  // TODO: wire to POST /complaints/{id}/evidence
  return <div>{uploading ? "Uploading..." : "Upload photo/video/audio"}</div>;
}
