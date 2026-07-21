"use client";

import { motion } from "framer-motion";
import {
  Brain,
  Code2,
  ShieldCheck,
  FileText,
  CheckCircle2,
  Loader2,
  Clock3,
} from "lucide-react";

interface Props {
  agentStatus: {
    planner: string;
    coding: string;
    reviewer: string;
    documentation: string;
  };
}

const agentInfo = [
  {
    key: "planner",
    title: "Planner",
    icon: Brain,
    description: "Designing software architecture",
  },
  {
    key: "coding",
    title: "Coding",
    icon: Code2,
    description: "Generating application code",
  },
  {
    key: "reviewer",
    title: "Reviewer",
    icon: ShieldCheck,
    description: "Reviewing quality & security",
  },
  {
    key: "documentation",
    title: "Documentation",
    icon: FileText,
    description: "Writing project documentation",
  },
];

export default function AgentPanel({
  agentStatus,
}: Props) {
  return (
    <div className="space-y-5 p-5">

      {agentInfo.map((agent) => {

        const status =
          agentStatus[
            agent.key as keyof typeof agentStatus
          ];

        return (
          <motion.div
            key={agent.key}
            whileHover={{ scale: 1.02 }}
            className="rounded-2xl border border-zinc-800 bg-zinc-950 p-5 shadow-lg"
          >

            <div className="flex items-center justify-between">

              <div className="flex items-center gap-4">

                <div className="rounded-xl bg-indigo-600/20 p-3">

                  <agent.icon
                    size={24}
                    className="text-indigo-400"
                  />

                </div>

                <div>

                  <h3 className="font-semibold text-lg">

                    {agent.title}

                  </h3>

                  <p className="text-xs text-zinc-500">

                    {agent.description}

                  </p>

                </div>

              </div>

              <StatusBadge status={status} />

            </div>

            <div className="mt-5">

              <ProgressBar status={status} />

            </div>

          </motion.div>
        );
      })}
    </div>
  );
}

function ProgressBar({
  status,
}: {
  status: string;
}) {

  let width = "0%";

  if (status === "working") width = "55%";

  if (status === "done") width = "100%";

  return (
    <div>

      <div className="mb-2 flex justify-between text-xs">

        <span className="text-zinc-500">

          Progress

        </span>

        <span className="text-zinc-400">

          {width}

        </span>

      </div>

      <div className="h-2 rounded-full bg-zinc-800">

        <motion.div
          initial={{ width: 0 }}
          animate={{ width }}
          transition={{
            duration: 0.7,
          }}
          className={`h-2 rounded-full ${
            status === "done"
              ? "bg-green-500"
              : status === "working"
              ? "bg-indigo-500"
              : "bg-zinc-700"
          }`}
        />

      </div>

    </div>
  );
}

function StatusBadge({
  status,
}: {
  status: string;
}) {

  if (status === "done") {
    return (
      <div className="flex items-center gap-2 rounded-full bg-green-500/20 px-3 py-1 text-green-400">

        <CheckCircle2 size={16} />

        Done

      </div>
    );
  }

  if (status === "working") {
    return (
      <div className="flex items-center gap-2 rounded-full bg-indigo-500/20 px-3 py-1 text-indigo-400">

        <Loader2
          size={16}
          className="animate-spin"
        />

        Working

      </div>
    );
  }

  return (
    <div className="flex items-center gap-2 rounded-full bg-zinc-700 px-3 py-1 text-zinc-400">

      <Clock3 size={16} />

      Waiting

    </div>
  );
}