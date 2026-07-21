import {
  CalendarDays,
  FolderKanban,
  FolderOpen,
} from "lucide-react";

interface Props {
  project: string;
  status: string;
  createdAt: string;
  totalFiles: number;
  projectPath: string;
}

export default function ProjectHeader({
  project,
  status,
  createdAt,
  totalFiles,
  projectPath,
}: Props) {
  return (
    <div className="rounded-3xl border border-zinc-200 bg-white p-8 shadow-sm transition-all duration-300 hover:shadow-lg dark:border-zinc-800 dark:bg-zinc-900">

      <div className="flex flex-col gap-6 lg:flex-row lg:items-start lg:justify-between">

        <div>

          <div className="flex items-center gap-4">

            <div className="rounded-2xl bg-indigo-600/15 p-4">

              <FolderKanban
                size={34}
                className="text-indigo-500"
              />

            </div>

            <div>

              <h1 className="text-4xl font-bold tracking-tight text-zinc-900 dark:text-white">

                {project}

              </h1>

              <p className="mt-2 text-zinc-600 dark:text-zinc-400">

                AI Generated Software Project

              </p>

            </div>

          </div>

        </div>

        <span className="inline-flex items-center rounded-full bg-green-500/10 px-4 py-2 text-sm font-semibold text-green-500">

          ● {status}

        </span>

      </div>

      <div className="mt-10 grid gap-6 md:grid-cols-3">

        <div className="rounded-2xl border border-zinc-200 bg-zinc-50 p-5 dark:border-zinc-800 dark:bg-zinc-950">

          <div className="flex items-center gap-2 text-indigo-500">

            <CalendarDays size={18} />

            <p className="text-sm font-medium text-zinc-600 dark:text-zinc-400">

              Generated

            </p>

          </div>

          <p className="mt-3 font-semibold text-zinc-900 dark:text-white">

            {createdAt}

          </p>

        </div>

        <div className="rounded-2xl border border-zinc-200 bg-zinc-50 p-5 dark:border-zinc-800 dark:bg-zinc-950">

          <div className="flex items-center gap-2 text-indigo-500">

            <FolderKanban size={18} />

            <p className="text-sm font-medium text-zinc-600 dark:text-zinc-400">

              Total Files

            </p>

          </div>

          <p className="mt-3 text-2xl font-bold text-zinc-900 dark:text-white">

            {totalFiles}

          </p>

        </div>

        <div className="rounded-2xl border border-zinc-200 bg-zinc-50 p-5 dark:border-zinc-800 dark:bg-zinc-950">

          <div className="flex items-center gap-2 text-indigo-500">

            <FolderOpen size={18} />

            <p className="text-sm font-medium text-zinc-600 dark:text-zinc-400">

              Project Location

            </p>

          </div>

          <p className="mt-3 truncate font-medium text-zinc-900 dark:text-white">

            {projectPath}

          </p>

        </div>

      </div>

    </div>
  );
}