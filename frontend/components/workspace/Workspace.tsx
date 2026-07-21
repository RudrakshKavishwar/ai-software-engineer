import PromptPanel from "./PromptPanel";
import AgentPanel from "../agent/AgentPanel";
import ActivityPanel from "../activity/ActivityPanel";
import ProjectExplorer from "../explorer/ProjectExplorer";
import CodeViewer from "../editor/CodeViewer";

import type { GeneratedFile } from "@/services/api";

interface WorkspaceProps {
  agentStatus: {
    planner: string;
    coding: string;
    reviewer: string;
    documentation: string;
  };

  setAgentStatus: React.Dispatch<React.SetStateAction<any>>;

  logs: string[];

  setLogs: React.Dispatch<React.SetStateAction<string[]>>;

  generatedFiles: GeneratedFile[];

  setGeneratedFiles: React.Dispatch<
    React.SetStateAction<GeneratedFile[]>
  >;

  selectedFile: GeneratedFile | null;

  setSelectedFile: React.Dispatch<
    React.SetStateAction<GeneratedFile | null>
  >;
}

export default function Workspace({
  agentStatus,
  setAgentStatus,
  logs,
  setLogs,
  generatedFiles,
  setGeneratedFiles,
  selectedFile,
  setSelectedFile,
}: WorkspaceProps) {
  return (
    <div className="flex flex-1 overflow-hidden">

      {/* Left Section */}
      <div className="flex flex-1 flex-col overflow-hidden">

        {/* Prompt Panel */}
        <div className="h-[320px] border-b border-zinc-800">
          <PromptPanel
            setAgentStatus={setAgentStatus}
            setLogs={setLogs}
            setGeneratedFiles={setGeneratedFiles}
            setSelectedFile={setSelectedFile}
          />
        </div>

        {/* Explorer + Code Viewer */}
        <div className="flex flex-1 overflow-hidden">

          {/* Project Explorer */}
          <div className="w-72 border-r border-zinc-800">
            <ProjectExplorer
              files={generatedFiles}
              selected={selectedFile}
              setSelected={setSelectedFile}
            />
          </div>

          {/* Code Viewer */}
          <div className="flex-1 overflow-hidden">
            <CodeViewer
              file={selectedFile}
            />
          </div>

        </div>

      </div>

      {/* AI Agents */}
      <aside className="w-80 border-l border-zinc-800 bg-[#111113]">

        <div className="border-b border-zinc-800 p-5">
          <h2 className="text-xl font-bold">
            AI Agents
          </h2>
        </div>

        <AgentPanel
          agentStatus={agentStatus}
        />

      </aside>

      {/* Activity Panel */}
      <div className="absolute bottom-0 left-72 right-80 h-56 border-t border-zinc-800 bg-[#09090b]">
        <ActivityPanel logs={logs} />
      </div>

    </div>
  );
}