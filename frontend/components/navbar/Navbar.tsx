"use client";

import { useState } from "react";

import {
  Bell,
  Search,
  Moon,
  Sun,
  Plus,
  Cpu,
  User,
  Settings,
  LogOut,
  KeyRound,
  ChevronDown,
} from "lucide-react";

export default function Navbar() {
  const [darkMode, setDarkMode] = useState(true);

  const [notificationOpen, setNotificationOpen] =
    useState(false);

  const [profileOpen, setProfileOpen] =
    useState(false);

  const notifications = [
    "Planner finished architecture.",
    "Coding Agent generated backend.",
    "Reviewer completed QA.",
    "README.md generated.",
  ];

  return (
    <header className="flex h-20 items-center justify-between border-b border-zinc-800 bg-[#09090b] px-8">

      {/* LEFT */}

      <div className="flex items-center gap-6">

        {/* Search */}

        <div className="relative w-[420px]">

          <Search
            size={18}
            className="absolute left-4 top-4 text-zinc-500"
          />

          <input
            placeholder="Search projects..."
            className="w-full rounded-2xl border border-zinc-800 bg-zinc-900 py-3 pl-11 pr-4 outline-none transition focus:border-indigo-500"
          />

        </div>

        {/* New Project */}

        <button className="flex items-center gap-2 rounded-xl bg-gradient-to-r from-indigo-600 to-violet-600 px-5 py-3 font-semibold shadow-lg shadow-indigo-500/25 transition hover:scale-105">

          <Plus size={18} />

          New Project

        </button>

      </div>

      {/* RIGHT */}

      <div className="flex items-center gap-5">

        {/* AI Status */}

        <div className="flex items-center gap-3 rounded-xl border border-zinc-800 bg-zinc-900 px-4 py-2">

          <Cpu
            size={18}
            className="text-indigo-400"
          />

          <div>

            <p className="text-sm font-semibold">

              AI Ready

            </p>

            <p className="text-xs text-green-400">

              ● Online

            </p>

          </div>

        </div>

        {/* Theme */}

        <button
          onClick={() =>
            setDarkMode(!darkMode)
          }
          className="rounded-xl bg-zinc-900 p-3 transition hover:bg-zinc-800"
        >

          {darkMode ? (
            <Moon size={20} />
          ) : (
            <Sun size={20} />
          )}

        </button>

        {/* Notifications */}

        <div className="relative">

          <button
            onClick={() =>
              setNotificationOpen(
                !notificationOpen
              )
            }
            className="relative rounded-xl bg-zinc-900 p-3 transition hover:bg-zinc-800"
          >

            <Bell size={20} />

            <span className="absolute right-2 top-2 h-2 w-2 rounded-full bg-red-500" />

          </button>

          {notificationOpen && (

            <div className="absolute right-0 mt-3 w-96 overflow-hidden rounded-2xl border border-zinc-800 bg-zinc-900 shadow-2xl">

              <div className="border-b border-zinc-800 p-5">

                <h2 className="font-bold">

                  Notifications

                </h2>

              </div>

              {notifications.map((item, index) => (

                <div
                  key={index}
                  className="border-b border-zinc-800 p-4 text-sm transition hover:bg-zinc-800"
                >

                  {item}

                </div>

              ))}

            </div>

          )}

        </div>

        {/* Profile */}

        <div className="relative">

          <button
            onClick={() =>
              setProfileOpen(
                !profileOpen
              )
            }
            className="flex items-center gap-3 rounded-full bg-zinc-900 px-3 py-2 transition hover:bg-zinc-800"
          >

            <div className="flex h-10 w-10 items-center justify-center rounded-full bg-gradient-to-r from-indigo-600 to-violet-600 font-bold">

              RK

            </div>

            <ChevronDown size={18} />

          </button>

          {profileOpen && (

            <div className="absolute right-0 mt-3 w-72 overflow-hidden rounded-2xl border border-zinc-800 bg-zinc-900 shadow-2xl">

              <div className="border-b border-zinc-800 p-5">

                <h2 className="font-bold">

                  Rudraksh Kavishwar

                </h2>

                <p className="mt-1 text-sm text-zinc-500">

                  AI Software Engineer

                </p>

              </div>

              <MenuItem
                icon={<User size={18} />}
                title="Profile"
              />

              <MenuItem
                icon={<KeyRound size={18} />}
                title="API Keys"
              />

              <MenuItem
                icon={<Settings size={18} />}
                title="Preferences"
              />

              <MenuItem
                icon={<LogOut size={18} />}
                title="Logout"
              />

            </div>

          )}

        </div>

      </div>

    </header>
  );
}

function MenuItem({
  icon,
  title,
}: {
  icon: React.ReactNode;
  title: string;
}) {
  return (
    <button className="flex w-full items-center gap-4 p-4 transition hover:bg-zinc-800">

      {icon}

      {title}

    </button>
  );
}