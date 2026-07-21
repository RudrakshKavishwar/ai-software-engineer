"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";

import AppShell from "@/components/ui/AppShell";
import ProjectHeader from "@/components/project/ProjectHeader";
import ProjectActions from "@/components/project/ProjectActions";
import ValidationCard from "@/components/project/ValidationCard";
import FileList from "@/components/project/FileList";
import FilePreview from "@/components/project/FilePreview";

const API =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

interface GeneratedFile {
  name: string;
  path: string;
  content: string;
  status: string;
  retries: number;
}

interface ProjectResponse {
  project: string;
  project_path: string;
  status: string;
  created_at: string;
  total_files: number;
  files: GeneratedFile[];
}

export default function ProjectPage() {
  const params = useParams();

  const projectName = decodeURIComponent(
    params.project as string
  );

  const [loading, setLoading] =
    useState(true);

  const [project, setProject] =
    useState<ProjectResponse | null>(null);

  const [selectedFile, setSelectedFile] =
    useState<GeneratedFile | null>(null);

  useEffect(() => {
    loadProject();
  }, [projectName]);

  async function loadProject() {
    try {
      setLoading(true);

      const res = await fetch(
        `${API}/projects/${encodeURIComponent(
          projectName
        )}`
      );

      if (!res.ok) {
        throw new Error(
          "Failed to load project."
        );
      }

      const data: ProjectResponse =
        await res.json();

      setProject(data);

      if (
        Array.isArray(data.files) &&
        data.files.length > 0
      ) {
        setSelectedFile(data.files[0]);
      } else {
        setSelectedFile(null);
      }
    } catch (err) {
      console.error(err);
      setProject(null);
    } finally {
      setLoading(false);
    }
  }

  if (loading) {
    return (
      <AppShell>
        <div className="flex h-full flex-col items-center justify-center gap-5">

          <div className="h-12 w-12 animate-spin rounded-full border-4 border-indigo-500 border-t-transparent" />

          <p className="text-zinc-500">

            Loading project...

          </p>

        </div>
      </AppShell>
    );
  }

  if (!project) {
    return (
      <AppShell>
        <div className="flex h-full flex-col items-center justify-center gap-4">

          <h2 className="text-3xl font-bold text-red-500">

            Project Not Found

          </h2>

          <p className="text-zinc-500">

            The requested project could not be loaded.

          </p>

        </div>
      </AppShell>
    );
  }

  return (
    <AppShell>

      <div className="min-h-full space-y-8 bg-white p-10 text-zinc-900 transition-colors duration-300 dark:bg-[#09090b] dark:text-white">

        {/* Header */}

        <ProjectHeader
          project={project.project}
          status={project.status}
          createdAt={project.created_at}
          totalFiles={project.total_files}
          projectPath={project.project_path}
        />

        {/* Actions */}

        <ProjectActions
          project={project.project}
        />

        {/* Validation */}

        <ValidationCard
          project={project.project}
        />

        {/* Files */}

        <div className="grid gap-8 xl:grid-cols-[350px_1fr]">

          <FileList
            files={project.files}
            selectedFile={selectedFile}
            onSelect={setSelectedFile}
          />

          <FilePreview
            file={selectedFile}
          />

        </div>

      </div>

    </AppShell>
  );
}