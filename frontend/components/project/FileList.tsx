"use client";

interface GeneratedFile {
  name: string;
  path: string;
  content: string;
  status: string;
  retries: number;
}

interface Props {
  files: GeneratedFile[];
  selectedFile: GeneratedFile | null;
  onSelect: (file: GeneratedFile) => void;
}

export default function FileList({
  files,
  selectedFile,
  onSelect,
}: Props) {
  return (
    <div className="rounded-3xl border border-zinc-800 bg-zinc-900">

      <div className="border-b border-zinc-800 p-5">

        <h2 className="text-xl font-bold">

          Generated Files

        </h2>

      </div>

      <div className="max-h-[700px] overflow-auto">

        {files.map((file) => (

          <button
            key={file.path}
            onClick={() => onSelect(file)}
            className={`flex w-full items-center justify-between border-b border-zinc-800 px-5 py-3 text-left transition ${
              selectedFile?.path === file.path
                ? "bg-indigo-600"
                : "hover:bg-zinc-800"
            }`}
          >

            <span className="truncate">

              📄 {file.path}

            </span>

            <span className="text-xs text-green-400">

              {file.status}

            </span>

          </button>

        ))}

      </div>

    </div>
  );
}