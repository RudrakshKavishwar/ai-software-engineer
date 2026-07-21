import AppShell from "@/components/ui/AppShell";

import GenerateForm from "@/components/generate/GenerateForm";
import PreviewPanel from "@/components/generate/PreviewPanel";
import ProgressTimeline from "@/components/generate/ProgressTimeline";

export default function GeneratePage() {
  return (
    <AppShell>

      <div className="min-h-full bg-[#09090b] p-10">

        {/* Header */}

        <div className="mb-10">

          <h1 className="text-5xl font-bold text-white">

            Generate Software

          </h1>

          <p className="mt-3 text-lg text-zinc-400">

            Describe your application and let BuildForge AI generate a complete production-ready project.

          </p>

        </div>

        {/* Main Content */}

        <div className="grid gap-8 xl:grid-cols-[2fr_1fr]">

          {/* Left Side */}

          <div className="space-y-8">

            <GenerateForm />

            <ProgressTimeline />

          </div>

          {/* Right Side */}

          <PreviewPanel />

        </div>

      </div>

    </AppShell>
  );
}