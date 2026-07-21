"use client";

import { useEffect, useState } from "react";

import {
  CheckCircle2,
  AlertTriangle,
  XCircle,
} from "lucide-react";

const API =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

interface Check {

  title: string;

  status: boolean;

  required?: boolean;

  count?: number;

}

interface Validation {

  score: number;

  checks: Check[];

}

export default function ValidationCard({

  project,

}: {

  project: string;

}) {

  const [loading, setLoading] = useState(true);

  const [report, setReport] =
    useState<Validation | null>(null);

  useEffect(() => {

    load();

  }, [project]);

  async function load() {

    try {

      const res = await fetch(
        `${API}/validator/${encodeURIComponent(project)}`
      );

      const data = await res.json();

      setReport(data);

    } catch (err) {

      console.error(err);

    } finally {

      setLoading(false);

    }

  }

  if (loading) {

    return (
      <div className="rounded-3xl border border-zinc-800 bg-zinc-900 p-8">

        Loading validation...

      </div>
    );

  }

  if (!report) return null;

  return (

    <div className="rounded-3xl border border-zinc-800 bg-zinc-900 p-8">

      <div className="mb-8 flex items-center justify-between">

        <div>

          <h2 className="text-2xl font-bold">

            Project Validation

          </h2>

          <p className="mt-2 text-zinc-400">

            Automatic quality inspection

          </p>

        </div>

        <div className="text-right">

          <p className="text-sm text-zinc-500">

            Score

          </p>

          <p className="text-4xl font-bold text-green-400">

            {report.score}%

          </p>

        </div>

      </div>

      <div className="space-y-4">

        {report.checks.map((item) => (

          <div
            key={item.title}
            className="flex items-center justify-between rounded-xl bg-zinc-950 p-4"
          >

            <div>

              <h3 className="font-semibold">

                {item.title}

              </h3>

              {item.count !== undefined && (

                <p className="text-sm text-zinc-500">

                  {item.count} files

                </p>

              )}

            </div>

            {item.status ? (

              <CheckCircle2
                className="text-green-400"
              />

            ) : item.required ? (

              <XCircle
                className="text-red-400"
              />

            ) : (

              <AlertTriangle
                className="text-yellow-400"
              />

            )}

          </div>

        ))}

      </div>

    </div>

  );

}