"use client";

import {
  FolderTree,
  Database,
  Layers3,
  Clock3,
  FileCode2,
  CheckCircle2,
} from "lucide-react";

const estimatedFiles = [
  "main.py",
  "database.py",
  "models.py",
  "schemas.py",
  "service.py",
  "routes.py",
  "requirements.txt",
  "Dockerfile",
  "README.md",
];

export default function PreviewPanel() {
  return (
    <div className="rounded-3xl border border-zinc-800 bg-zinc-900 p-8">

      {/* Header */}

      <div className="mb-8">

        <h2 className="text-3xl font-bold">

          Project Preview

        </h2>

        <p className="mt-2 text-zinc-400">

          BuildForge AI will automatically design the architecture before generation.

        </p>

      </div>

      {/* Architecture */}

      <div className="space-y-4">

        <div className="flex items-center justify-between rounded-2xl bg-zinc-950 p-5">

          <div className="flex items-center gap-3">

            <Layers3
              size={22}
              className="text-indigo-400"
            />

            <span>Backend</span>

          </div>

          <span className="text-zinc-400">

            FastAPI

          </span>

        </div>

        <div className="flex items-center justify-between rounded-2xl bg-zinc-950 p-5">

          <div className="flex items-center gap-3">

            <FolderTree
              size={22}
              className="text-sky-400"
            />

            <span>Frontend</span>

          </div>

          <span className="text-zinc-400">

            React

          </span>

        </div>

        <div className="flex items-center justify-between rounded-2xl bg-zinc-950 p-5">

          <div className="flex items-center gap-3">

            <Database
              size={22}
              className="text-green-400"
            />

            <span>Database</span>

          </div>

          <span className="text-zinc-400">

            PostgreSQL

          </span>

        </div>

      </div>

      {/* Estimated Files */}

      <div className="mt-10">

        <h3 className="mb-5 text-xl font-semibold">

          Estimated Files

        </h3>

        <div className="space-y-3">

          {estimatedFiles.map((file) => (

            <div
              key={file}
              className="flex items-center gap-3 rounded-xl bg-zinc-950 p-3"
            >

              <FileCode2
                size={18}
                className="text-indigo-400"
              />

              <span>

                {file}

              </span>

            </div>

          ))}

        </div>

      </div>

      {/* Summary */}

      <div className="mt-10 space-y-4">

        <div className="flex items-center justify-between rounded-xl bg-zinc-950 p-4">

          <div className="flex items-center gap-2">

            <Clock3
              size={18}
              className="text-yellow-400"
            />

            <span>Estimated Time</span>

          </div>

          <span className="font-semibold">

            ~2 Minutes

          </span>

        </div>

        <div className="flex items-center justify-between rounded-xl bg-zinc-950 p-4">

          <div className="flex items-center gap-2">

            <CheckCircle2
              size={18}
              className="text-green-400"
            />

            <span>AI Confidence</span>

          </div>

          <span className="font-semibold text-green-400">

            98%

          </span>

        </div>

      </div>

    </div>
  );
}