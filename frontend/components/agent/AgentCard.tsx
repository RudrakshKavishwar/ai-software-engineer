"use client";

import {
  Brain,
  Code2,
  ShieldCheck,
  CheckCircle2,
  FileText,
  Rocket,
} from "lucide-react";

interface Props {
  name: string;
  description: string;
  status: string;
  jobs: number;
  icon: string;
}

function getIcon(icon: string) {
  switch (icon) {
    case "brain":
      return <Brain size={26} className="text-purple-400" />;

    case "code":
      return <Code2 size={26} className="text-blue-400" />;

    case "shield":
      return <ShieldCheck size={26} className="text-green-400" />;

    case "check":
      return <CheckCircle2 size={26} className="text-emerald-400" />;

    case "file":
      return <FileText size={26} className="text-yellow-400" />;

    case "rocket":
      return <Rocket size={26} className="text-orange-400" />;

    default:
      return <Brain size={26} />;
  }
}

export default function AgentCard({
  name,
  description,
  status,
  jobs,
  icon,
}: Props) {
  return (
    <div className="rounded-3xl border border-zinc-800 bg-zinc-900 p-6 transition-all duration-300 hover:-translate-y-1 hover:border-indigo-500">

      <div className="flex items-start justify-between">

        <div className="rounded-2xl bg-zinc-800 p-4">

          {getIcon(icon)}

        </div>

        <span
          className={`rounded-full px-3 py-1 text-xs font-semibold ${
            status === "Online"
              ? "bg-green-500/20 text-green-400"
              : "bg-yellow-500/20 text-yellow-400"
          }`}
        >
          ● {status}
        </span>

      </div>

      <h2 className="mt-6 text-2xl font-bold">

        {name}

      </h2>

      <p className="mt-3 text-sm leading-6 text-zinc-400">

        {description}

      </p>

      <div className="mt-8 flex items-center justify-between border-t border-zinc-800 pt-5">

        <div>

          <p className="text-xs uppercase tracking-wider text-zinc-500">

            Jobs Completed

          </p>

          <h3 className="mt-1 text-2xl font-bold">

            {jobs}

          </h3>

        </div>

        <button className="rounded-xl bg-indigo-600 px-4 py-2 text-sm font-semibold transition hover:bg-indigo-500">

          View

        </button>

      </div>

    </div>
  );
}