"use client";

import { useState } from "react";
import {
  Sparkles,
  Database,
  Code2,
  Rocket,
} from "lucide-react";

import {
  generateProject,
  type GeneratedFile,
} from "@/services/api";

interface Props {
  setAgentStatus: React.Dispatch<React.SetStateAction<any>>;

  setLogs: React.Dispatch<
    React.SetStateAction<string[]>
  >;

  setGeneratedFiles: React.Dispatch<
    React.SetStateAction<GeneratedFile[]>
  >;

  setSelectedFile: React.Dispatch<
    React.SetStateAction<GeneratedFile | null>
  >;
}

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

export default function PromptPanel({
  setAgentStatus,
  setLogs,
  setGeneratedFiles,
  setSelectedFile,
}: Props) {
  const [projectName, setProjectName] = useState("");
  const [description, setDescription] = useState("");

  const [loading, setLoading] = useState(false);

  const [stack, setStack] = useState("FastAPI");
  const [database, setDatabase] = useState("PostgreSQL");

  function updateStatus(
    planner: string,
    coding: string,
    reviewer: string,
    documentation: string
  ) {
    setAgentStatus({
      planner,
      coding,
      reviewer,
      documentation,
    });
  }

  function addLog(message: string) {
    setLogs((prev) => [...prev, message]);
  }

  async function handleGenerate() {
    if (!projectName.trim()) {
      addLog("❌ Project name is required.");
      return;
    }

    if (!description.trim()) {
      addLog("❌ Project description is required.");
      return;
    }

    try {
      setLoading(true);

      setLogs([]);

      updateStatus(
        "working",
        "idle",
        "idle",
        "idle"
      );

      addLog("🧠 Planner started...");
      addLog("📋 Reading project requirements...");

      await new Promise((r) => setTimeout(r, 700));

      updateStatus(
        "done",
        "working",
        "idle",
        "idle"
      );

      addLog("📐 Designing software architecture...");
      addLog("💻 Generating backend structure...");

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

      const result = await generateProject(prompt);

      console.log(result);

      // Store generated files returned from backend
      setGeneratedFiles(result.files);

      // Automatically open the first file
      if (result.files.length > 0) {
        setSelectedFile(result.files[0]);
      }

      updateStatus(
        "done",
        "done",
        "working",
        "idle"
      );

      addLog("🛡 Reviewing generated source code...");

      await new Promise((r) => setTimeout(r, 600));

      updateStatus(
        "done",
        "done",
        "done",
        "working"
      );

      addLog("📄 Creating documentation...");
      addLog("📦 Packaging generated project...");

      await new Promise((r) => setTimeout(r, 600));

      updateStatus(
        "done",
        "done",
        "done",
        "done"
      );

      addLog("✅ Project generated successfully.");

    } catch (error) {

      console.error(error);

      updateStatus(
        "idle",
        "idle",
        "idle",
        "idle"
      );

      if (error instanceof Error) {
        addLog(`❌ ${error.message}`);
      } else {
        addLog("❌ Unknown error occurred.");
      }

    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="flex h-full flex-col overflow-auto">

      {/* Header */}

      <div className="border-b border-zinc-800 p-8">

        <div className="flex items-center gap-3">

          <Sparkles
            size={30}
            className="text-indigo-500"
          />

          <div>

            <h2 className="text-3xl font-bold">

              Generate Software

            </h2>

            <p className="mt-1 text-zinc-400">

              Describe your application and let BuildForge AI build it.

            </p>

          </div>

        </div>

      </div>

      <div className="space-y-8 p-8">

        {/* Project Name */}

        <div>

          <label className="mb-3 block font-semibold">

            Project Name

          </label>

          <input
            value={projectName}
            onChange={(e) =>
              setProjectName(e.target.value)
            }
            placeholder="Hospital Management System"
            className="w-full rounded-xl border border-zinc-700 bg-zinc-900 p-4 outline-none transition focus:border-indigo-500"
          />

        </div>

        {/* Description */}

        <div>

          <label className="mb-3 block font-semibold">

            Description

          </label>

          <textarea
            rows={8}
            value={description}
            onChange={(e) =>
              setDescription(e.target.value)
            }
            placeholder="Build a production-ready Hospital Management System using FastAPI, React and PostgreSQL..."
            className="w-full rounded-xl border border-zinc-700 bg-zinc-900 p-4 outline-none transition focus:border-indigo-500"
          />

        </div>

        {/* Tech Stack */}

        <div>

          <div className="mb-3 flex items-center gap-2">

            <Code2 size={20} />

            <span className="font-semibold">

              Tech Stack

            </span>

          </div>

          <div className="grid grid-cols-3 gap-3">

            {stacks.map((item) => (

              <button
                key={item}
                type="button"
                onClick={() => setStack(item)}
                className={`rounded-xl border p-3 transition ${
                  stack === item
                    ? "border-indigo-500 bg-indigo-600"
                    : "border-zinc-700 bg-zinc-900 hover:border-indigo-500"
                }`}
              >
                {item}
              </button>

            ))}

          </div>

        </div>

        {/* Database */}

        <div>

          <div className="mb-3 flex items-center gap-2">

            <Database size={20} />

            <span className="font-semibold">

              Database

            </span>

          </div>

          <div className="grid grid-cols-2 gap-3">

            {databases.map((item) => (

              <button
                key={item}
                type="button"
                onClick={() => setDatabase(item)}
                className={`rounded-xl border p-3 transition ${
                  database === item
                    ? "border-green-500 bg-green-600"
                    : "border-zinc-700 bg-zinc-900 hover:border-green-500"
                }`}
              >
                {item}
              </button>

            ))}

          </div>

        </div>

        {/* Generate Button */}

        <button
          disabled={loading}
          onClick={handleGenerate}
          className="flex w-full items-center justify-center gap-3 rounded-xl bg-gradient-to-r from-indigo-600 to-purple-600 py-5 text-lg font-bold transition hover:scale-[1.02] disabled:cursor-not-allowed disabled:opacity-50"
        >

          <Rocket size={22} />

          {loading
            ? "Generating Software..."
            : "🚀 Generate Software"}

        </button>

      </div>

    </div>
  );
}