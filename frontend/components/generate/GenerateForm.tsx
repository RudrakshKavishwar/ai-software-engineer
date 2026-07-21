"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { toast } from "sonner";

import {
  Rocket,
  Code2,
  Database,
  Sparkles,
  Loader2,
} from "lucide-react";

import { useGeneration } from "@/context/GenerationContext";

const stacks = [
  "React",
  "Next.js",
  "FastAPI",
  "Node.js",
  "Django",
  "Flutter",
];

const databases = [
  "PostgreSQL",
  "MongoDB",
  "MySQL",
  "SQLite",
];

export default function GenerateForm() {
  const router = useRouter();

  const { loading, generate } = useGeneration();

  const [projectName, setProjectName] = useState("");
  const [description, setDescription] = useState("");

  const [stack, setStack] = useState("FastAPI");
  const [database, setDatabase] = useState("PostgreSQL");

  async function handleGenerate() {
    if (loading) return;

    if (!projectName.trim()) {
      toast.error("Project name is required.");
      return;
    }

    if (!description.trim()) {
      toast.error("Project description is required.");
      return;
    }

    const prompt = `
Project Name:
${projectName}

Description:
${description}

Tech Stack:
${stack}

Database:
${database}
`;

    try {
      toast.loading("Generating project...", {
        id: "generate-project",
      });

      await generate(prompt);

      toast.success("Project generated successfully!", {
        id: "generate-project",
      });

      router.push("/projects");
    } catch (err) {
      console.error(err);

      toast.error("Failed to generate project.", {
        id: "generate-project",
      });
    }
  }

  return (
    <div className="rounded-3xl border border-zinc-800 bg-zinc-900 p-8">

      {/* Header */}

      <div className="mb-8 flex items-center gap-3">

        <div className="rounded-xl bg-indigo-600 p-3">
          <Sparkles size={24} />
        </div>

        <div>

          <h2 className="text-3xl font-bold">
            New Software Project
          </h2>

          <p className="text-zinc-400">
            Describe your application and let BuildForge AI build it.
          </p>

        </div>

      </div>

      {/* Project Name */}

      <div className="mb-6">

        <label className="mb-2 block font-medium">
          Project Name
        </label>

        <input
          disabled={loading}
          value={projectName}
          onChange={(e) => setProjectName(e.target.value)}
          placeholder="Hospital Management System"
          className="w-full rounded-xl border border-zinc-700 bg-zinc-950 px-4 py-4 outline-none transition focus:border-indigo-500 disabled:cursor-not-allowed disabled:opacity-50"
        />

      </div>

      {/* Description */}

      <div className="mb-6">

        <label className="mb-2 block font-medium">
          Project Description
        </label>

        <textarea
          rows={8}
          disabled={loading}
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          placeholder="Build a production-ready hospital management system..."
          className="w-full rounded-xl border border-zinc-700 bg-zinc-950 px-4 py-4 outline-none transition focus:border-indigo-500 disabled:cursor-not-allowed disabled:opacity-50"
        />

      </div>

      {/* Tech Stack */}

      <div className="mb-6">

        <div className="mb-3 flex items-center gap-2">
          <Code2 size={18} />
          <span className="font-semibold">
            Tech Stack
          </span>
        </div>

        <div className="grid grid-cols-3 gap-3">

          {stacks.map((item) => (

            <button
              key={item}
              type="button"
              disabled={loading}
              onClick={() => setStack(item)}
              className={`rounded-xl border p-3 transition disabled:cursor-not-allowed disabled:opacity-50 ${
                stack === item
                  ? "border-indigo-500 bg-indigo-600"
                  : "border-zinc-700 bg-zinc-950 hover:border-indigo-500"
              }`}
            >
              {item}
            </button>

          ))}

        </div>

      </div>

      {/* Database */}

      <div className="mb-8">

        <div className="mb-3 flex items-center gap-2">
          <Database size={18} />
          <span className="font-semibold">
            Database
          </span>
        </div>

        <div className="grid grid-cols-2 gap-3">

          {databases.map((item) => (

            <button
              key={item}
              type="button"
              disabled={loading}
              onClick={() => setDatabase(item)}
              className={`rounded-xl border p-3 transition disabled:cursor-not-allowed disabled:opacity-50 ${
                database === item
                  ? "border-green-500 bg-green-600"
                  : "border-zinc-700 bg-zinc-950 hover:border-green-500"
              }`}
            >
              {item}
            </button>

          ))}

        </div>

      </div>

      {/* Generate Button */}

      <button
        onClick={handleGenerate}
        disabled={loading}
        className="flex w-full items-center justify-center gap-3 rounded-xl bg-gradient-to-r from-indigo-600 to-purple-600 py-5 text-lg font-bold transition hover:scale-[1.01] disabled:cursor-not-allowed disabled:opacity-60"
      >

        {loading ? (
          <>
            <Loader2
              size={22}
              className="animate-spin"
            />
            Generating...
          </>
        ) : (
          <>
            <Rocket size={22} />
            Generate Software
          </>
        )}

      </button>

    </div>
  );
}