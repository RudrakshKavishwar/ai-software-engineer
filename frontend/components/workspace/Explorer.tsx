"use client";

import { useState } from "react";

import {
  ChevronDown,
  FolderOpen,
  FileCode2,
  Search,
} from "lucide-react";

import { useGeneration } from "@/context/GenerationContext";

export default function Explorer() {
  const {
    files,
    selectedFile,
    setSelectedFile,
  } = useGeneration();

  const [search, setSearch] = useState("");

  const filtered = files.filter((file) => {
    const name =
      file.name ||
      file.path.split("/").pop() ||
      "";

    return name
      .toLowerCase()
      .includes(search.toLowerCase());
  });

  return (
    <div className="flex h-full flex-col bg-[#0f0f10]">

      {/* Header */}

      <div className="border-b border-zinc-800 p-5">

        <h2 className="text-xl font-bold">

          Explorer

        </h2>

        <p className="text-sm text-zinc-500">

          Generated Project

        </p>

      </div>

      {/* Search */}

      <div className="border-b border-zinc-800 p-4">

        <div className="relative">

          <Search
            size={16}
            className="absolute left-3 top-3 text-zinc-500"
          />

          <input
            value={search}
            onChange={(e) =>
              setSearch(e.target.value)
            }
            placeholder="Search files..."
            className="w-full rounded-lg bg-zinc-900 py-2 pl-9 pr-3 outline-none"
          />

        </div>

      </div>

      {/* Project Folder */}

      <div className="flex items-center gap-2 border-b border-zinc-800 px-4 py-3">

        <ChevronDown
          size={15}
          className="text-zinc-500"
        />

        <FolderOpen
          size={18}
          className="text-yellow-400"
        />

        <span className="font-semibold">

          Project

        </span>

      </div>

      {/* File List */}

      <div className="flex-1 overflow-auto p-2">

        {filtered.length === 0 ? (

          <div className="mt-10 text-center text-zinc-500">

            No generated files

          </div>

        ) : (

          filtered.map((file) => {

            const filename =
              file.name ||
              file.path.split("/").pop() ||
              "Unknown File";

            return (

              <button
                key={file.path}
                onClick={() =>
                  setSelectedFile(file)
                }
                className={`mb-1 flex w-full items-center gap-3 rounded-lg px-3 py-2 text-left transition-all ${
                  selectedFile?.path === file.path
                    ? "bg-indigo-600 text-white"
                    : "text-zinc-300 hover:bg-zinc-800"
                }`}
              >

                <FileCode2
                  size={16}
                  className="text-sky-400"
                />

                <span className="truncate">

                  {filename}

                </span>

              </button>

            );

          })

        )}

      </div>

      {/* Footer */}

      <div className="border-t border-zinc-800 p-3 text-center text-sm text-zinc-500">

        {files.length} file{files.length !== 1 ? "s" : ""}

      </div>

    </div>
  );
}