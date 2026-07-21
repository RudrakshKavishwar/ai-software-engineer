"use client";
import {
  useTheme,
} from "@/context/ThemeContext";

import { useAuth } from "@/context/AuthContext";

import {
  useMemo,
  useState,
  useEffect,
  useRef,
} from "react";

import {
  usePathname,
  useRouter,
} from "next/navigation";

import {
  Search,
  Bell,
  Moon,
  Sun,
  UserCircle2,
  Cpu,
  Server,
  ChevronRight,
  Command,
  FolderKanban,
  Settings,
  LayoutDashboard,
  Bot,
} from "lucide-react";

import SearchModal from "@/components/search/SearchModal";

const API =
  process.env.NEXT_PUBLIC_API_URL ||
  "http://127.0.0.1:8000";

export default function Topbar() {
  const pathname = usePathname();
  const router = useRouter();

  const {
  user,
  logout,
} = useAuth();

  const [backendOnline, setBackendOnline] =
    useState(false);

  const {
    resolvedTheme,
    toggleTheme,
  } = useTheme();

  const [profileOpen, setProfileOpen] =
    useState(false);

  const [notificationOpen, setNotificationOpen] =
    useState(false);

  const [searchOpen, setSearchOpen] =
    useState(false);

  const profileRef =
    useRef<HTMLDivElement>(null);

  const notificationRef =
    useRef<HTMLDivElement>(null);

  const pageName = useMemo(() => {
    if (pathname === "/") return "Dashboard";

    return pathname
      .replace("/", "")
      .replace("-", " ")
      .replace(/\b\w/g, (c) =>
        c.toUpperCase()
      );
  }, [pathname]);

  // -------------------------
  // Backend Health
  // -------------------------

  async function checkBackend() {
    try {
      const res = await fetch(
        `${API}/health`
      );

      setBackendOnline(res.ok);
    } catch {
      setBackendOnline(false);
    }
  }

  useEffect(() => {
    checkBackend();

    const interval =
      setInterval(checkBackend, 60000);

    return () =>
      clearInterval(interval);
  }, []);

  // -------------------------
  // Outside click
  // -------------------------

  useEffect(() => {
    function close(e: MouseEvent) {
      if (
        profileRef.current &&
        !profileRef.current.contains(
          e.target as Node
        )
      ) {
        setProfileOpen(false);
      }

      if (
        notificationRef.current &&
        !notificationRef.current.contains(
          e.target as Node
        )
      ) {
        setNotificationOpen(false);
      }
    }

    document.addEventListener(
      "mousedown",
      close
    );

    return () =>
      document.removeEventListener(
        "mousedown",
        close
      );
  }, []);

  // -------------------------
  // Ctrl + K
  // -------------------------

  useEffect(() => {
    function handleShortcut(
      e: KeyboardEvent
    ) {
      if (
        (e.ctrlKey || e.metaKey) &&
        e.key.toLowerCase() === "k"
      ) {
        e.preventDefault();
        setSearchOpen(true);
      }
    }

    window.addEventListener(
      "keydown",
      handleShortcut
    );

    return () =>
      window.removeEventListener(
        "keydown",
        handleShortcut
      );
  }, []);

  return (
    <>
      <header className="sticky top-0 z-50 flex h-20 items-center justify-between border-b border-zinc-200 bg-white/95 px-8 backdrop-blur-xl transition-colors duration-300 dark:border-zinc-800 dark:bg-[#09090b]/95">

        {/* Left */}

        <div>

          <div className="flex items-center gap-2 text-sm text-zinc-500 dark:text-zinc-400">

            <span>

              BuildForge AI

            </span>

            <ChevronRight size={15} />

            <span className="text-zinc-900 dark:text-white">

              {pageName}

            </span>

          </div>

          <h1 className="mt-2 text-2xl font-bold text-zinc-900 dark:text-white">

            {pageName}

          </h1>

        </div>

        {/* Search */}

        <div className="hidden xl:flex">

          <button
            onClick={() =>
              setSearchOpen(true)
            }
            className="flex w-[430px] items-center justify-between rounded-2xl border border-zinc-200 bg-zinc-100 px-4 py-3 transition hover:border-indigo-500 dark:border-zinc-800 dark:bg-zinc-900"
          >

            <div className="flex items-center gap-3">

              <Search
                size={18}
                className="text-zinc-500"
              />

              <span className="text-sm text-zinc-500">

                Search projects, agents, files...

              </span>

            </div>

            <div className="flex items-center gap-1 rounded-lg border border-zinc-300 dark:border-zinc-700 px-2 py-1 text-xs text-zinc-500">

              <Command size={13} />

              K

            </div>

          </button>

        </div>

        {/* Right */}

        <div className="flex items-center gap-4">

          <div className="hidden rounded-xl border border-zinc-200 bg-zinc-100 px-4 py-2 lg:flex lg:items-center lg:gap-2 dark:border-zinc-800 dark:bg-zinc-900">

            <Server
              size={17}
              className={
                backendOnline
                  ? "text-green-400"
                  : "text-red-400"
              }
            />

            <span className="text-sm">

              {backendOnline
                ? "Backend Online"
                : "Backend Offline"}

            </span>

          </div>

          <div className="hidden rounded-xl border border-zinc-200 bg-zinc-100 px-4 py-2 lg:flex lg:items-center lg:gap-2 dark:border-zinc-800 dark:bg-zinc-900">

            <Cpu
              size={17}
              className={
                backendOnline
                  ? "text-indigo-400"
                  : "text-zinc-500"
              }
            />

            <span className="text-sm">

              {backendOnline
                ? "AI Engine Ready"
                : "AI Offline"}

            </span>

          </div>

          <button
            onClick={toggleTheme}
            className="rounded-xl border border-zinc-200 bg-zinc-100 p-3 transition hover:border-indigo-500 dark:border-zinc-800 dark:bg-zinc-900"
          >

            {resolvedTheme === "dark"
              ? <Sun size={18} />
              : <Moon size={18} />
            }

          </button>

          <div
            className="relative"
            ref={notificationRef}
          >

            <button
              onClick={() =>
                setNotificationOpen(
                  !notificationOpen
                )
              }
              className="relative rounded-xl border border-zinc-200 bg-zinc-100 p-3 transition hover:border-indigo-500 dark:border-zinc-800 dark:bg-zinc-900"
            >

              <Bell size={19} />

              <span className="absolute right-2 top-2 h-2 w-2 rounded-full bg-red-500" />

            </button>

            {notificationOpen && (

              <div className="absolute right-0 mt-3 w-80 rounded-2xl border border-zinc-200 bg-white shadow-xl dark:border-zinc-800 dark:bg-zinc-900">

                <div className="border-b border-zinc-200 dark:border-zinc-800 p-4 font-semibold">

                  Notifications

                </div>

                <div className="space-y-2 p-4 text-sm">

                  <div>🚀 Project generation completed</div>

                  <div>✅ Validator passed</div>

                  <div>📦 Download available</div>

                </div>

              </div>

            )}

          </div>

          <div
            className="relative"
            ref={profileRef}
          >

            <button
              onClick={() =>
                setProfileOpen(
                  !profileOpen
                )
              }
              className="flex items-center gap-3 rounded-2xl border border-zinc-200 bg-zinc-100 px-4 py-2 transition hover:border-indigo-500 dark:border-zinc-800 dark:bg-zinc-900"
            >

              <UserCircle2
                size={34}
                className="text-indigo-400"
              />

              <div className="hidden text-left md:block">

              <h3 className="text-sm font-semibold text-zinc-900 dark:text-white">
                {user?.name ?? "Guest"}
              </h3>

              <p className="text-xs text-zinc-500">
                {user?.email ?? "Not signed in"}
              </p>

              </div>

            </button>

            {profileOpen && (

              <div className="absolute right-0 mt-3 w-64 overflow-hidden rounded-2xl border border-zinc-200 bg-white shadow-xl dark:border-zinc-800 dark:bg-zinc-900">

                <button
                  onClick={() => {
                    router.push("/");
                    setProfileOpen(false);
                  }}
                  className="flex w-full items-center gap-3 px-5 py-3 hover:bg-zinc-100 dark:hover:bg-zinc-800"
                >

                  <LayoutDashboard size={18} />

                  Dashboard

                </button>

                <button
                  onClick={() => {
                    router.push("/projects");
                    setProfileOpen(false);
                  }}
                  className="flex w-full items-center gap-3 px-5 py-3 hover:bg-zinc-100 dark:hover:bg-zinc-800"
                >

                  <FolderKanban size={18} />

                  Projects

                </button>

                <button
                  onClick={() => {
                    router.push("/agents");
                    setProfileOpen(false);
                  }}
                  className="flex w-full items-center gap-3 px-5 py-3 hover:bg-zinc-100 dark:hover:bg-zinc-800"
                >

                  <Bot size={18} />

                  AI Agents

                </button>

                <button
                  onClick={() => {
                    router.push("/settings");
                    setProfileOpen(false);
                  }}
                  className="flex w-full items-center gap-3 px-5 py-3 hover:bg-zinc-100 dark:hover:bg-zinc-800"
                >

                  <Settings size={18} />

                  Settings

                </button>

                <button
                  onClick={() => {
                    router.push("/profile");
                    setProfileOpen(false);
                  }}
                  className="flex w-full items-center gap-3 px-5 py-3 hover:bg-zinc-100 dark:hover:bg-zinc-800"
                >
                  <UserCircle2 size={18} />
                  Profile
                </button>

                <div className="my-2 border-t border-zinc-200 dark:border-zinc-800" />

                <button
                  onClick={() => {
                    logout();
                    router.replace("/login");
                    setProfileOpen(false);
                  }}
                  className="flex w-full items-center gap-3 px-5 py-3 text-red-500 hover:bg-zinc-100 dark:hover:bg-zinc-800"
                >
                  Logout
                </button>

              </div>

            )}

          </div>

        </div>

      </header>

      <SearchModal
        open={searchOpen}
        onClose={() =>
          setSearchOpen(false)
        }
      />
    </>
  );
}