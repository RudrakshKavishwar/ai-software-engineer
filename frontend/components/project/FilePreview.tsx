interface GeneratedFile {
  name: string;
  path: string;
  content: string;
  status: string;
  retries: number;
}

interface Props {
  file: GeneratedFile | null;
}

export default function FilePreview({
  file,
}: Props) {

  if (!file) {
    return (
      <div className="flex h-full items-center justify-center rounded-3xl border border-zinc-800 bg-zinc-900 text-zinc-500">

        Select a file

      </div>
    );
  }

  return (
    <div className="rounded-3xl border border-zinc-800 bg-zinc-900">

      <div className="border-b border-zinc-800 px-6 py-4">

        <h2 className="font-semibold">

          {file.path}

        </h2>

      </div>

      <pre className="max-h-[700px] overflow-auto p-6 text-sm leading-7 text-zinc-300">

        <code>

          {file.content}

        </code>

      </pre>

    </div>
  );
}