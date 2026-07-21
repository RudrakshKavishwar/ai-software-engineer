import AppShell from "@/components/ui/AppShell";

import GenerateForm from "@/components/generate/GenerateForm";
import PreviewPanel from "@/components/generate/PreviewPanel";
import ProgressTimeline from "@/components/generate/ProgressTimeline";

export default function GeneratePage() {
  return (
    <AppShell>
      <div className="min-h-full bg-[#09090b]">

        {/* Page Header */}

        <div className="border-b border-zinc-800 px-10 py-8">

          <h1 className="text-5xl font-bold text-white">

            Generate Software

          </h1>

          <p className="mt-3 max-w-3xl text-lg text-zinc-400">

            Describe your application and let BuildForge AI design,
            generate, review, and deliver a complete production-ready
            software project using multiple AI agents.

          </p>

        </div>

        {/* Main Content */}

        <div className="mx-auto max-w-[1700px] p-8">

          <div className="grid gap-8 xl:grid-cols-[1.8fr_1fr]">

            {/* Left Panel */}

            <GenerateForm />

            {/* Right Panel */}

            <div className="space-y-8">

              <PreviewPanel />

              <ProgressTimeline />

            </div>

          </div>

        </div>

      </div>
    </AppShell>
  );
}