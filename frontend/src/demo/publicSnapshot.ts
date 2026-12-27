export interface PublicBriefcaseSnapshot {
  generated_at?: string;
}

export function getPublicBriefcaseSnapshot(): PublicBriefcaseSnapshot | null {
  return null;
}

export function subscribePublicSnapshot(
  _cb: (snap: PublicBriefcaseSnapshot | null) => void
): () => void {
  return () => {};
}

export function formatSnapshotAge(_iso?: string | null): string {
  return "";
}
