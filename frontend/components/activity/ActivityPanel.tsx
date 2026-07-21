"use client";

import { Terminal } from "lucide-react";

interface Props {
  logs: string[];
}

export default function ActivityPanel({
  logs,
}: Props) {
  return (
    <div className="flex h-full flex-col bg-zinc-950">

      <div className="flex items-center gap-3 border-b border-zinc-800 p-5">

        <Terminal
          className="text-green-400"
          size={22}
        />

        <h2 className="text-xl font-semibold">
          AI Activity
        </h2>

      </div>

      <div className="flex-1 overflow-y-auto p-5">

        {logs.length === 0 ? (

          <div className="rounded-xl border border-dashed border-zinc-700 p-6 text-center text-zinc-500">

            Waiting for project generation...

          </div>

        ) : (

          <div className="space-y-3">

            {logs.map((log, index) => (

              <div
                key={index}
                className="rounded-xl border border-zinc-800 bg-zinc-900 p-3 text-sm"
              >
                {log}
              </div>

            ))}

          </div>

        )}

      </div>

    </div>
  );
}