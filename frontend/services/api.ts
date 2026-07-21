const API_URL =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

export interface GeneratedFile {
  name: string;
  path: string;
  content: string;
  status: string;
  retries: number;
}

export interface ProjectResponse {
  project: string;
  project_path: string;
  files: GeneratedFile[];
  total_files: number;
  progress: number;
}

export interface StartGenerationResponse {
  status: string;
  message: string;
}

// ---------------------------------------------------------
// Start Generation
// ---------------------------------------------------------

export async function generateProject(
  query: string
): Promise<StartGenerationResponse> {

  const response = await fetch(
    `${API_URL}/engine/`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        query,
      }),
    }
  );

  if (!response.ok) {

    const error =
      await response.text();

    throw new Error(error);

  }

  return response.json();

}

// ---------------------------------------------------------
// Get Latest Generated Project
// ---------------------------------------------------------

export async function getLatestProject(): Promise<ProjectResponse> {

  const response = await fetch(
    `${API_URL}/projects/latest`,
    {
      cache: "no-store",
    }
  );

  if (!response.ok) {

    const error =
      await response.text();

    throw new Error(error);

  }

  return response.json();

}