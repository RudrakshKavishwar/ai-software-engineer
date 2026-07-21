"use client";

import {
  FileCode2,
  Copy,
  Check,
} from "lucide-react";

import { useState } from "react";

import { useGeneration } from "@/context/GenerationContext";

export default function Editor() {
  const { selectedFile } = useGeneration();

  const [copied, setCopied] =
    useState(false);

  async function copyCode() {

    if (!selectedFile) return;

    await navigator.clipboard.writeText(
      selectedFile.content
    );

    setCopied(true);

    setTimeout(() => {

      setCopied(false);

    }, 1500);

  }

  if (!selectedFile) {

    return (

      <div className="flex h-full items-center justify-center bg-[#0d1117]">

        <div className="text-center">

          <FileCode2
            size={60}
            className="mx-auto mb-5 text-zinc-700"
          />

          <h2 className="text-3xl font-bold">

            No File Selected

          </h2>

          <p className="mt-2 text-zinc-500">

            Select a file from the Explorer.

          </p>

        </div>

      </div>

    );

  }

  return (

    <div className="flex h-full flex-col bg-[#0d1117]">

      {/* Header */}

      <div className="flex items-center justify-between border-b border-zinc-800 px-6 py-4">

        <div>

          <h2 className="text-lg font-semibold">

            {selectedFile.name}

          </h2>

          <p className="text-sm text-zinc-500">

            {selectedFile.path}

          </p>

        </div>

        <button
          onClick={copyCode}
          className="flex items-center gap-2 rounded-lg border border-zinc-700 px-4 py-2 transition hover:bg-zinc-800"
        >

          {copied ? (

            <>

              <Check
                size={18}
                className="text-green-400"
              />

              Copied

            </>

          ) : (

            <>

              <Copy size={18} />

              Copy

            </>

          )}

        </button>

      </div>

      {/* Code */}

      <div className="flex-1 overflow-auto">

        <pre className="p-6">

          <code className="font-mono whitespace-pre-wrap text-[14px] leading-7 text-green-400">

            {selectedFile.content}

          </code>

        </pre>

      </div>

      {/* Footer */}

      <div className="border-t border-zinc-800 px-6 py-3 text-sm text-zinc-500">

        Status

        <span className="ml-2 text-green-400">

          {selectedFile.status}

        </span>

      </div>

    </div>

  );

}