"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useState } from "react";
import { useAuth } from "@/context/AuthContext";

import {
  LayoutDashboard,
  Rocket,
  FolderKanban,
  Bot,
  History,
  Settings,
  UserCircle2,
  PanelLeftClose,
  PanelLeftOpen,
  Sparkles,
} from "lucide-react";

const navigation = [
  {
    title: "Dashboard",
    href: "/",
    icon: LayoutDashboard,
  },
  {
    title: "Generate",
    href: "/generate",
    icon: Rocket,
  },
  {
    title: "Projects",
    href: "/projects",
    icon: FolderKanban,
  },
  {
    title: "AI Agents",
    href: "/agents",
    icon: Bot,
  },
  {
    title: "History",
    href: "/history",
    icon: History,
  },
  {
    title: "Settings",
    href: "/settings",
    icon: Settings,
  },
];

export default function Sidebar() {
  const pathname = usePathname();
  const { user } = useAuth();

  const [collapsed, setCollapsed] =
    useState(false);

  return (
    <aside
      className={`border-r border-zinc-200 bg-white transition-all duration-300 dark:border-zinc-800 dark:bg-[#09090b] ${
        collapsed ? "w-24" : "w-72"
      }`}
    >
      <div className="flex h-full flex-col">

        {/* Logo */}

        <div className="border-b border-zinc-200 p-6 dark:border-zinc-800">

          <div className="flex items-center justify-between">

            <div className="flex items-center gap-3">

              <div className="rounded-xl bg-indigo-600 p-3 text-white">

                <Sparkles size={22} />

              </div>

              {!collapsed && (

                <div>

                  <h1 className="text-xl font-bold text-zinc-900 dark:text-white">

                    BuildForge AI

                  </h1>

                  <p className="text-xs text-zinc-500 dark:text-zinc-400">

                    AI Software Engineer

                  </p>

                </div>

              )}

            </div>

            <button
              onClick={() =>
                setCollapsed(!collapsed)
              }
              className="rounded-lg p-2 text-zinc-700 transition hover:bg-zinc-100 dark:text-zinc-300 dark:hover:bg-zinc-800"
            >

              {collapsed ? (
                <PanelLeftOpen size={18} />
              ) : (
                <PanelLeftClose size={18} />
              )}

            </button>

          </div>

        </div>

        {/* Navigation */}

        <nav className="flex-1 space-y-2 p-4">

          {navigation.map((item) => {

            const Icon = item.icon;

            const active =
              pathname === item.href;

            return (

              <Link
                key={item.title}
                href={item.href}
                className={`flex items-center gap-4 rounded-xl px-4 py-3 transition-all duration-300 ${
                  active
                    ? "bg-indigo-600 text-white shadow-lg"
                    : "text-zinc-600 hover:bg-zinc-100 hover:text-zinc-900 dark:text-zinc-400 dark:hover:bg-zinc-900 dark:hover:text-white"
                }`}
              >

                <Icon size={21} />

                {!collapsed && (

                  <span className="font-medium">

                    {item.title}

                  </span>

                )}

              </Link>

            );

          })}

        </nav>

        {/* Footer */}

        <div className="border-t border-zinc-200 p-4 dark:border-zinc-800">

          <Link
            href="/profile"
            className="flex items-center gap-3 rounded-xl bg-zinc-100 p-3 transition hover:bg-zinc-200 dark:bg-zinc-900 dark:hover:bg-zinc-800"
          >

            <UserCircle2
              size={40}
              className="text-indigo-500"
            />

            {!collapsed && (

              <div>

            <h3 className="font-semibold text-zinc-900 dark:text-white">
              {user?.name ?? "Guest"}
            </h3>

            <p className="text-xs text-zinc-500">
              {user?.email ?? "Not signed in"}
            </p>

              </div>

            )}

          </Link>

        </div>

      </div>

    </aside>
  );
}