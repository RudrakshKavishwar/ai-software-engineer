"use client";

import { ReactNode } from "react";

import Sidebar from "../sidebar/Sidebar";
import Topbar from "./Topbar";

import ProtectedRoute from "@/components/auth/ProtectedRoute";

interface Props {
  children: ReactNode;
}

export default function AppShell({
  children,
}: Props) {
  return (
    <ProtectedRoute>

      <div className="flex h-screen bg-white text-zinc-900 transition-colors duration-300 dark:bg-[#09090b] dark:text-white">

        <Sidebar />

        <div className="flex flex-1 flex-col overflow-hidden bg-white transition-colors duration-300 dark:bg-[#09090b]">

          <Topbar />

          <main className="flex-1 overflow-auto bg-white transition-colors duration-300 dark:bg-[#09090b]">

            {children}

          </main>

        </div>

      </div>

    </ProtectedRoute>
  );
}