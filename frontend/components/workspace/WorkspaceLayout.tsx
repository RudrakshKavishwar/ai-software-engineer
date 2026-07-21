import Explorer from "./Explorer";
import Editor from "./Editor";
import Copilot from "./Copilot";
import Terminal from "./Terminal";

export default function WorkspaceLayout() {
  return (
    <div className="flex h-[calc(100vh-80px)] flex-col bg-[#09090b]">

      <div className="flex flex-1 overflow-hidden">

        <div className="w-72 border-r border-zinc-800">

          <Explorer />

        </div>

        <div className="flex-1 border-r border-zinc-800">

          <Editor />

        </div>

        <div className="w-96">

          <Copilot />

        </div>

      </div>

      <div className="h-60 border-t border-zinc-800">

        <Terminal />

      </div>

    </div>
  );
}