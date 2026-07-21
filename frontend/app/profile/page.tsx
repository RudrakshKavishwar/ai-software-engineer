"use client";

import { useRouter } from "next/navigation";

import AppShell from "@/components/ui/AppShell";
import { useAuth } from "@/context/AuthContext";
import { useTheme } from "@/context/ThemeContext";

import {
  UserCircle2,
  Mail,
  CalendarDays,
  FolderKanban,
  FileCode2,
  Bot,
  Moon,
  LogOut,
} from "lucide-react";

export default function ProfilePage() {
  const router = useRouter();

  const {
    user,
    logout,
  } = useAuth();

  const {
    resolvedTheme,
  } = useTheme();

  function handleLogout() {
    logout();
    router.replace("/login");
  }

  return (
    <AppShell>

      <div className="min-h-full bg-white p-10 transition-colors duration-300 dark:bg-[#09090b]">

        {/* Header */}

        <div className="mb-10">

          <h1 className="text-5xl font-bold text-zinc-900 dark:text-white">

            My Profile

          </h1>

          <p className="mt-3 text-zinc-600 dark:text-zinc-400">

            Manage your BuildForge AI account.

          </p>

        </div>

        {/* Profile Card */}

        <div className="rounded-3xl border border-zinc-200 bg-white p-10 shadow-sm transition-colors duration-300 dark:border-zinc-800 dark:bg-zinc-900">

          <div className="flex flex-col items-center">

            <UserCircle2
              size={120}
              className="text-indigo-500"
            />

            <h2 className="mt-5 text-3xl font-bold text-zinc-900 dark:text-white">

              {user?.name ?? "Guest"}

            </h2>

            <p className="mt-2 text-zinc-500">

              {user?.email ?? "-"}

            </p>

          </div>

          {/* Stats */}

          <div className="mt-12 grid gap-6 md:grid-cols-2 xl:grid-cols-4">

            <StatCard
              icon={<FolderKanban size={22} />}
              title="Projects"
              value="18"
            />

            <StatCard
              icon={<FileCode2 size={22} />}
              title="Files"
              value="1,248"
            />

            <StatCard
              icon={<Bot size={22} />}
              title="AI Requests"
              value="532"
            />

            <StatCard
              icon={<Moon size={22} />}
              title="Theme"
              value={
                resolvedTheme.charAt(0).toUpperCase() +
                resolvedTheme.slice(1)
              }
            />

          </div>

          {/* Information */}

          <div className="mt-12 grid gap-6 md:grid-cols-2">

            <InfoCard
              icon={<Mail size={20} />}
              label="Email Address"
              value={user?.email ?? "-"}
            />

            <InfoCard
              icon={<CalendarDays size={20} />}
              label="Member Since"
              value="July 2026"
            />

          </div>

          {/* Logout */}

          <div className="mt-12">

            <button
              onClick={handleLogout}
              className="flex items-center gap-3 rounded-xl bg-red-600 px-8 py-4 font-semibold text-white transition-all duration-300 hover:bg-red-500 hover:shadow-lg"
            >

              <LogOut size={20} />

              Logout

            </button>

          </div>

        </div>

      </div>

    </AppShell>
  );
}

function StatCard({
  icon,
  title,
  value,
}: {
  icon: React.ReactNode;
  title: string;
  value: string;
}) {
  return (
    <div className="rounded-2xl border border-zinc-200 bg-zinc-50 p-6 shadow-sm transition-all duration-300 hover:-translate-y-1 hover:shadow-lg dark:border-zinc-800 dark:bg-zinc-950">

      <div className="mb-4 text-indigo-500">

        {icon}

      </div>

      <p className="text-sm text-zinc-500">

        {title}

      </p>

      <h3 className="mt-2 text-2xl font-bold text-zinc-900 dark:text-white">

        {value}

      </h3>

    </div>
  );
}

function InfoCard({
  icon,
  label,
  value,
}: {
  icon: React.ReactNode;
  label: string;
  value: string;
}) {
  return (
    <div className="flex items-center gap-5 rounded-2xl border border-zinc-200 bg-zinc-50 p-6 shadow-sm transition-all duration-300 hover:-translate-y-1 hover:shadow-lg dark:border-zinc-800 dark:bg-zinc-950">

      <div className="text-indigo-500">

        {icon}

      </div>

      <div>

        <p className="text-sm text-zinc-500">

          {label}

        </p>

        <p className="mt-1 font-semibold text-zinc-900 dark:text-white">

          {value}

        </p>

      </div>

    </div>
  );
}