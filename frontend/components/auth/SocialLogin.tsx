"use client";

import {
  Globe,
  UserRound,
} from "lucide-react";

export default function SocialLogin() {
  return (
    <div className="space-y-4">

      <div className="relative">

        <div className="absolute inset-0 flex items-center">
          <div className="w-full border-t border-zinc-300 dark:border-zinc-700" />
        </div>

        <div className="relative flex justify-center">

          <span className="bg-white px-4 text-sm text-zinc-500 dark:bg-[#09090b]">

            OR CONTINUE WITH

          </span>

        </div>

      </div>

      <div className="grid grid-cols-2 gap-4">

        <button
          type="button"
          className="flex items-center justify-center gap-3 rounded-xl border border-zinc-300 bg-white py-3 font-medium transition hover:border-indigo-500 dark:border-zinc-700 dark:bg-zinc-900"
        >

          <Globe size={18} />

          Google

        </button>

        <button
          type="button"
          className="flex items-center justify-center gap-3 rounded-xl border border-zinc-300 bg-white py-3 font-medium transition hover:border-indigo-500 dark:border-zinc-700 dark:bg-zinc-900"
        >

          <UserRound size={18} />

          GitHub

        </button>

      </div>

    </div>
  );
}