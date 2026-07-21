"use client";

import Link from "next/link";
import { Sparkles } from "lucide-react";

export default function Logo() {
  return (
    <Link
      href="/"
      className="inline-flex items-center gap-4"
    >
      <div className="flex h-16 w-16 items-center justify-center rounded-2xl bg-gradient-to-br from-indigo-600 to-violet-600 shadow-lg shadow-indigo-500/30">

        <Sparkles
          size={30}
          className="text-white"
        />

      </div>

      <div>

        <h1 className="text-3xl font-extrabold tracking-tight">

          BuildForge AI

        </h1>

        <p className="mt-1 text-sm text-zinc-600 dark:text-zinc-400">

          AI Software Engineer

        </p>

      </div>

    </Link>
  );
}