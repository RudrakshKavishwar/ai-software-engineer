"use client";

import {
  createContext,
  useContext,
  useState,
  ReactNode,
  Dispatch,
  SetStateAction,
} from "react";

import {
  generateProject,
  getLatestProject,
  type GeneratedFile,
} from "@/services/api";

const API =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

interface ProgressResponse {
  status: string;
  progress: number;
  current_file: string | null;
  completed_files: string[];
  failed_files: string[];
  logs: string[];
}

export interface NotificationItem {
  id: number;
  title: string;
  description: string;
  time: string;
}

interface ContextType {
  loading: boolean;

  progress: number;

  currentStep: string;

  currentFile: string | null;

  completedFiles: string[];

  files: GeneratedFile[];

  selectedFile: GeneratedFile | null;

  setSelectedFile: Dispatch<
    SetStateAction<GeneratedFile | null>
  >;

  logs: string[];

  notifications: NotificationItem[];

  generate: (
    prompt: string
  ) => Promise<void>;
}

const GenerationContext =
  createContext<ContextType | null>(null);

export function GenerationProvider({
  children,
}: {
  children: ReactNode;
}) {

  const [loading, setLoading] =
    useState(false);

  const [progress, setProgress] =
    useState(0);

  const [currentStep, setCurrentStep] =
    useState("Idle");

  const [currentFile, setCurrentFile] =
    useState<string | null>(null);

  const [completedFiles, setCompletedFiles] =
    useState<string[]>([]);

  const [files, setFiles] =
    useState<GeneratedFile[]>([]);

  const [selectedFile, setSelectedFile] =
    useState<GeneratedFile | null>(null);

  const [logs, setLogs] =
    useState<string[]>([]);

  const [notifications, setNotifications] =
    useState<NotificationItem[]>([]);

  // ------------------------------------
  // Progress API
  // ------------------------------------

  async function pollProgress() {

    try {

      const res = await fetch(
        `${API}/progress`,
        {
          cache: "no-store",
          headers: {
            "Cache-Control": "no-cache",
          },
        }
      );

      if (!res.ok) return null;

      const data: ProgressResponse =
        await res.json();

      setProgress(data.progress);

      setCurrentStep(data.status);

      setCurrentFile(data.current_file);

      setCompletedFiles(data.completed_files);

      setLogs([...data.logs]);

      return data;

    } catch {

      return null;

    }

  }

  // ------------------------------------
  // Notifications
  // ------------------------------------

  function pushNotification(
    title: string,
    description: string
  ) {

    setNotifications((prev) => [

      {
        id: Date.now() + Math.random(),
        title,
        description,
        time: new Date().toLocaleTimeString(),
      },

      ...prev,

    ]);

  }

  // ------------------------------------
  // Generate Project
  // ------------------------------------

  async function generate(
    prompt: string
  ) {

    setLoading(true);

    setFiles([]);

    setSelectedFile(null);

    setLogs([]);

    setCompletedFiles([]);

    setCurrentFile(null);

    setProgress(0);

    setCurrentStep("Planning");

    setNotifications([]);

    pushNotification(
      "Generation Started",
      "BuildForge AI has started creating your software."
    );

    try {

      await generateProject(prompt);

      let completed = false;

      while (!completed) {

        await new Promise(resolve =>
          setTimeout(resolve, 300)
        );

        const state =
          await pollProgress();

        if (!state) {
          continue;
        }

        if (
          state.status ===
          "Completed"
        ) {

          completed = true;

          const result =
            await getLatestProject();

          setFiles(result.files);

          if (
            result.files.length > 0
          ) {

            setSelectedFile(
              result.files[0]
            );

          }

          pushNotification(
            "Project Generated",
            `${result.files.length} files generated successfully.`
          );

          pushNotification(
            "Generation Completed",
            "Your software project is ready."
          );

          setProgress(100);

          setCurrentStep(
            "Completed"
          );

          break;

        }

        if (
          state.status ===
          "Failed"
        ) {

          completed = true;

          setCurrentStep(
            "Failed"
          );

          pushNotification(
            "Generation Failed",
            "Something went wrong during generation."
          );

          break;

        }

      }

    } catch (err) {

      console.error(err);

      setCurrentStep(
        "Failed"
      );

      pushNotification(
        "Generation Failed",
        "Something went wrong during generation."
      );

    } finally {

      setLoading(false);

    }

  }

  return (

    <GenerationContext.Provider
      value={{
        loading,
        progress,
        currentStep,
        currentFile,
        completedFiles,
        files,
        selectedFile,
        setSelectedFile,
        logs,
        notifications,
        generate,
      }}
    >

      {children}

    </GenerationContext.Provider>

  );

}

export function useGeneration() {

  const ctx =
    useContext(
      GenerationContext
    );

  if (!ctx) {

    throw new Error(
      "GenerationProvider missing"
    );

  }

  return ctx;

}