"use client";

import { useEffect, useRef, useState } from "react";

import {
  Brain,
  Layers3,
  Code2,
  ShieldCheck,
  FileText,
  CheckCircle2,
  Loader2,
  FileCode2,
  Clock3,
} from "lucide-react";

import { useGeneration } from "@/context/GenerationContext";

const workflow = [
  {
    title: "Planning",
    description: "Understanding project requirements",
    key: "Planning",
    icon: Brain,
  },
  {
    title: "Architecture",
    description: "Designing project architecture",
    key: "Architecture",
    icon: Layers3,
  },
  {
    title: "Generating",
    description: "Generating source code",
    key: "Generating",
    icon: Code2,
  },
  {
    title: "Reviewing",
    description: "AI reviewing generated code",
    key: "Reviewing",
    icon: ShieldCheck,
  },
  {
    title: "Saving",
    description: "Writing files to disk",
    key: "Saving",
    icon: FileCode2,
  },
  {
    title: "Completed",
    description: "Project completed",
    key: "Completed",
    icon: CheckCircle2,
  },
];

export default function ProgressTimeline() {
  const {
    loading,
    progress,
    currentStep,
    currentFile,
    completedFiles,
    logs,
  } = useGeneration();

  const currentIndex = workflow.findIndex(
    (step) => step.key === currentStep
  );

  const logRef = useRef<HTMLDivElement>(null);

  const [seconds, setSeconds] = useState(0);

  useEffect(() => {
    let timer: NodeJS.Timeout;

    if (loading) {
      timer = setInterval(() => {
        setSeconds((s) => s + 1);
      }, 1000);
    }

    return () => clearInterval(timer);
  }, [loading]);

  useEffect(() => {
    if (loading) return;

    setSeconds(0);
  }, [loading]);

  useEffect(() => {
    if (logRef.current) {
      logRef.current.scrollTop =
        logRef.current.scrollHeight;
    }
  }, [logs]);

  const generatedFiles = completedFiles.length;

  return (
    <div className="rounded-3xl border border-zinc-800 bg-zinc-900 p-8">

      {/* Header */}

      <div className="mb-8">

        <h2 className="text-2xl font-bold">
          AI Generation Progress
        </h2>

        <p className="mt-2 text-zinc-400">
          Live workflow executed by BuildForge AI.
        </p>

      </div>

      {/* Stats */}

      <div className="mb-8 grid grid-cols-3 gap-4">

        <div className="rounded-xl bg-zinc-950 p-4">

          <Clock3
            className="mb-2 text-indigo-400"
            size={18}
          />

          <p className="text-xs text-zinc-500">
            Elapsed
          </p>

          <p className="mt-1 text-xl font-bold">
            {seconds}s
          </p>

        </div>

        <div className="rounded-xl bg-zinc-950 p-4">

          <FileCode2
            className="mb-2 text-green-400"
            size={18}
          />

          <p className="text-xs text-zinc-500">
            Files
          </p>

          <p className="mt-1 text-xl font-bold">
            {generatedFiles}
          </p>

        </div>

        <div className="rounded-xl bg-zinc-950 p-4">

          <Loader2
            className={`mb-2 ${
              loading
                ? "animate-spin text-indigo-400"
                : "text-green-400"
            }`}
            size={18}
          />

          <p className="text-xs text-zinc-500">
            Status
          </p>

          <p className="mt-1 text-sm font-semibold">
            {loading
              ? currentStep
              : "Ready"}
          </p>

        </div>

      </div>

      {/* Progress */}

      <div className="mb-8">

        <div className="mb-2 flex justify-between text-sm">

          <span>{currentStep}</span>

          <span>{progress}%</span>

        </div>

        <div className="h-3 overflow-hidden rounded-full bg-zinc-800">

          <div
            className="h-full rounded-full bg-gradient-to-r from-indigo-500 to-purple-600 transition-all duration-500"
            style={{
              width: `${progress}%`,
            }}
          />

        </div>

      </div>

      {/* Current File */}

      <div className="mb-8 rounded-xl border border-zinc-800 bg-zinc-950 p-4">

        <p className="text-xs uppercase tracking-wide text-zinc-500">
          Current Activity
        </p>

        <p className="mt-2 break-all font-mono text-sm text-indigo-400">
          {currentFile ?? "Waiting..."}
        </p>

      </div>

      {/* Timeline */}

      <div className="space-y-5">

        {workflow.map((step, index) => {

          const Icon = step.icon;

          const completed =
            index < currentIndex;

          const active =
            currentStep === step.key;

          return (

            <div
              key={step.key}
              className="flex gap-4"
            >

              <div
                className={`rounded-xl p-3 ${
                  completed
                    ? "bg-green-600"
                    : active
                    ? "bg-indigo-600"
                    : "bg-zinc-800"
                }`}
              >

                <Icon size={20} />

              </div>

              <div className="flex-1">

                <div className="flex items-center justify-between">

                  <h3 className="font-semibold">

                    {step.title}

                  </h3>

                  <span className="text-sm">

                    {completed
                      ? "✔"
                      : active
                      ? "Running"
                      : "Pending"}

                  </span>

                </div>

                <p className="text-sm text-zinc-500">

                  {step.description}

                </p>

              </div>

            </div>

          );

        })}

      </div>

      {/* Logs */}

      <div className="mt-10">

        <h3 className="mb-4 text-lg font-semibold">
          Live Logs
        </h3>

        <div
          ref={logRef}
          className="max-h-56 overflow-y-auto rounded-2xl bg-[#0d1117] p-4"
        >

          {logs.length === 0 ? (

            <p className="text-zinc-500">
              Waiting to start...
            </p>

          ) : (

            logs.map((log, index) => {

              let color = "text-zinc-300";

              if (log.includes("✅")) {
                color = "text-green-400";
              } else if (log.includes("❌")) {
                color = "text-red-400";
              } else if (log.includes("🧠")) {
                color = "text-indigo-400";
              } else if (
                log.includes("📄") ||
                log.includes("🤖")
              ) {
                color = "text-yellow-400";
              } else if (log.includes("🔍")) {
                color = "text-blue-400";
              } else if (log.includes("💾")) {
                color = "text-cyan-400";
              }

              return (

                <div
                  key={index}
                  className={`mb-2 font-mono text-sm ${color}`}
                >

                  {log}

                </div>

              );

            })

          )}

        </div>

      </div>

    </div>
  );
}