"use client";

import {
  CheckCircle2,
  Loader2,
} from "lucide-react";

import { useGeneration } from "@/context/GenerationContext";

export default function GenerationProgress() {

  const {
    progress,
    currentStep,
    logs,
    loading,
  } = useGeneration();

  if (!loading && progress === 0)
    return null;

  return (

    <div className="mt-10 rounded-3xl border border-zinc-800 bg-zinc-900 p-8">

      <h2 className="text-2xl font-bold">

        AI Generation

      </h2>

      <p className="mt-2 text-zinc-400">

        Current Step

      </p>

      <div className="mt-3 flex items-center gap-3">

        {loading ? (
          <Loader2
            className="animate-spin"
            size={20}
          />
        ) : (
          <CheckCircle2
            className="text-green-500"
            size={20}
          />
        )}

        <span className="font-medium">

          {currentStep}

        </span>

      </div>

      {/* Progress */}

      <div className="mt-8">

        <div className="mb-2 flex justify-between text-sm">

          <span>

            Progress

          </span>

          <span>

            {progress}%

          </span>

        </div>

        <div className="h-3 rounded-full bg-zinc-800">

          <div
            className="h-full rounded-full bg-gradient-to-r from-indigo-500 to-purple-600 transition-all duration-500"
            style={{
              width: `${progress}%`,
            }}
          />

        </div>

      </div>

      {/* Logs */}

      <div className="mt-8">

        <h3 className="mb-4 font-semibold">

          Generation Logs

        </h3>

        <div className="max-h-64 overflow-auto rounded-xl bg-zinc-950 p-4">

          {logs.map((log, index) => (

            <div
              key={index}
              className="mb-2 text-sm text-zinc-300"
            >

              {log}

            </div>

          ))}

        </div>

      </div>

    </div>

  );

}