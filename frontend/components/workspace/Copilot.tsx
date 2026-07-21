"use client";

import {
  Bot,
  Wand2,
  Bug,
  FileText,
  Sparkles,
} from "lucide-react";

import { useGeneration } from "@/context/GenerationContext";

export default function Copilot() {
  const { selectedFile } = useGeneration();

  const actions = [
    {
      title: "Explain Code",
      icon: Sparkles,
      color: "bg-indigo-600",
    },
    {
      title: "Refactor",
      icon: Wand2,
      color: "bg-purple-600",
    },
    {
      title: "Find Bugs",
      icon: Bug,
      color: "bg-red-600",
    },
    {
      title: "Generate Docs",
      icon: FileText,
      color: "bg-emerald-600",
    },
  ];

  return (
    <div className="flex h-full flex-col bg-[#0f0f10]">

      {/* Header */}

      <div className="border-b border-zinc-800 p-5">

        <div className="flex items-center gap-3">

          <Bot
            size={28}
            className="text-indigo-400"
          />

          <div>

            <h2 className="text-xl font-bold">

              AI Copilot

            </h2>

            <p className="text-sm text-zinc-500">

              Your AI coding assistant

            </p>

          </div>

        </div>

      </div>

      {/* Current File */}

      <div className="border-b border-zinc-800 p-5">

        <p className="text-xs uppercase text-zinc-500">

          Active File

        </p>

        <p className="mt-2 truncate font-medium">

          {selectedFile
            ? selectedFile.name
            : "No file selected"}

        </p>

      </div>

      {/* Actions */}

      <div className="flex-1 space-y-4 p-5">

        {actions.map((action) => {

          const Icon = action.icon;

          return (

            <button
              key={action.title}
              disabled={!selectedFile}
              className={`flex w-full items-center gap-4 rounded-xl border border-zinc-800 p-4 transition ${
                selectedFile
                  ? "hover:border-indigo-500 hover:bg-zinc-900"
                  : "cursor-not-allowed opacity-50"
              }`}
            >

              <div
                className={`rounded-lg p-3 ${action.color}`}
              >

                <Icon size={20} />

              </div>

              <div className="text-left">

                <h3 className="font-semibold">

                  {action.title}

                </h3>

                <p className="text-sm text-zinc-500">

                  Coming soon

                </p>

              </div>

            </button>

          );

        })}

      </div>

      {/* Footer */}

      <div className="border-t border-zinc-800 p-5">

        <div className="rounded-xl bg-zinc-900 p-4">

          <p className="text-sm text-zinc-400">

            💡 Future versions will allow you to explain,
            refactor, debug, optimize, and document the
            selected file directly from this panel.

          </p>

        </div>

      </div>

    </div>
  );
}