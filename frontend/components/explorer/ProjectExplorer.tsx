"use client";

import { useMemo, useState } from "react";
import {
  FolderOpen,
  FileCode2,
  Search,
  ChevronDown,
} from "lucide-react";

import type { GeneratedFile } from "@/services/api";

interface Props {
  files: GeneratedFile[];

  selected: GeneratedFile | null;

  setSelected: (
    file: GeneratedFile
  ) => void;
}

export default function ProjectExplorer({
  files,
  selected,
  setSelected,
}: Props) {

  const [search, setSearch] = useState("");

  console.log(
    "Explorer Files:",
    JSON.stringify(files, null, 2)
  );

  const filteredFiles = useMemo(() => {

    return files.filter((file) => {

      if (!file || typeof file !== "object") {
        return false;
      }

      const filename =
        typeof file.name === "string" && file.name.length > 0
          ? file.name
          : typeof file.path === "string"
          ? file.path.split("/").pop() ?? ""
          : "";

      return filename
        .toLowerCase()
        .includes(search.toLowerCase());

    });

  }, [files, search]);

  return (

    <div className="flex h-full flex-col bg-[#0f0f10]">

      {/* Header */}

      <div className="border-b border-zinc-800 p-5">

        <h2 className="text-2xl font-bold">

          Explorer

        </h2>

        <p className="mt-1 text-sm text-zinc-500">

          Generated Project Files

        </p>

      </div>

      {/* Search */}

      <div className="border-b border-zinc-800 p-4">

        <div className="relative">

          <Search
            size={17}
            className="absolute left-3 top-3 text-zinc-500"
          />

          <input
            value={search}
            onChange={(e) =>
              setSearch(e.target.value)
            }
            placeholder="Search file..."
            className="w-full rounded-lg bg-zinc-900 py-2 pl-10 pr-3 outline-none"
          />

        </div>

      </div>

      {/* Folder */}

      <div className="flex items-center gap-2 border-b border-zinc-800 px-4 py-3">

        <ChevronDown
          size={16}
          className="text-zinc-500"
        />

        <FolderOpen
          size={18}
          className="text-yellow-400"
        />

        <span className="font-semibold">

          backend

        </span>

      </div>

      {/* Files */}

      <div className="flex-1 overflow-auto p-2">

        {filteredFiles.length === 0 ? (

          <div className="mt-10 text-center text-zinc-500">

            No generated files found.

          </div>

        ) : (

          filteredFiles.map((file, index) => {

            const filename =
              typeof file.name === "string" && file.name.length > 0
                ? file.name
                : typeof file.path === "string"
                ? file.path.split("/").pop() ?? `File ${index + 1}`
                : `File ${index + 1}`;

            return (

              <button
                key={`${file.path ?? "unknown"}-${index}`}
                onClick={() => setSelected(file)}
                className={`mb-1 flex w-full items-center gap-3 rounded-lg px-3 py-2 text-left transition-all ${
                  selected?.path === file.path
                    ? "bg-indigo-600 text-white"
                    : "hover:bg-zinc-800"
                }`}
              >

                <FileCode2
                  size={17}
                  className="text-sky-400"
                />

                <div className="flex flex-col">

                  <span className="truncate">

                    {filename}

                  </span>

                  <span className="text-xs text-zinc-500 truncate">

                    {file.path ?? "Unknown Path"}

                  </span>

                </div>

              </button>

            );

          })

        )}

      </div>

      {/* Footer */}

      <div className="border-t border-zinc-800 p-3 text-center text-sm text-zinc-500">

        {filteredFiles.length} file(s)

      </div>

    </div>

  );

}