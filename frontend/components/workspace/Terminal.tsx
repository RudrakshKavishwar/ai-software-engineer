"use client";

import {
  CheckCircle2,
  Loader2,
  Circle,
  Terminal as TerminalIcon,
} from "lucide-react";

import { useGeneration } from "@/context/GenerationContext";

export default function Terminal() {
  const {
    logs,
    loading,
    progress,
    currentStep,
  } = useGeneration();

  const agents = [
    "Planner",
    "Architecture",
    "Generator",
    "Reviewer",
    "Documentation",
    "Completed",
  ];

  function getStatus(agent: string) {
    const current = agents.indexOf(currentStep);
    const index = agents.indexOf(agent);

    if (!loading && currentStep === "Completed")
      return "done";

    if (index < current)
      return "done";

    if (index === current)
      return "running";

    return "pending";
  }

  return (
    <div className="flex h-full bg-[#09090b]">

      {/* Left Panel */}

      <div className="w-80 border-r border-zinc-800">

        <div className="border-b border-zinc-800 p-4">

          <div className="flex items-center gap-2">

            <TerminalIcon
              size={20}
              className="text-indigo-400"
            />

            <h2 className="font-bold">

              AI Pipeline

            </h2>

          </div>

        </div>

        <div className="space-y-3 p-4">

          {agents.map((agent) => {

            const status = getStatus(agent);

            return (

              <div
                key={agent}
                className="flex items-center gap-3"
              >

                {status === "done" && (

                  <CheckCircle2
                    size={18}
                    className="text-green-500"
                  />

                )}

                {status === "running" && (

                  <Loader2
                    size={18}
                    className="animate-spin text-indigo-500"
                  />

                )}

                {status === "pending" && (

                  <Circle
                    size={16}
                    className="text-zinc-600"
                  />

                )}

                <span>

                  {agent}

                </span>

              </div>

            );

          })}

        </div>

      </div>

      {/* Right Panel */}

      <div className="flex flex-1 flex-col">

        <div className="border-b border-zinc-800 p-4">

          <div className="flex items-center justify-between">

            <span className="font-semibold">

              Build Progress

            </span>

            <span>

              {progress}%

            </span>

          </div>

          <div className="mt-3 h-2 rounded-full bg-zinc-800">

            <div
              className="h-2 rounded-full bg-gradient-to-r from-indigo-500 to-purple-500 transition-all duration-500"
              style={{
                width: `${progress}%`,
              }}
            />

          </div>

        </div>

        {/* Logs */}

        <div className="flex-1 overflow-auto p-4 font-mono text-sm">

          {logs.length === 0 ? (

            <div className="text-zinc-500">

              Waiting for generation...

            </div>

          ) : (

            logs.map((log, index) => (

              <div
                key={index}
                className="mb-2 text-zinc-300"
              >

                {log}

              </div>

            ))

          )}

        </div>

      </div>

    </div>
  );
}