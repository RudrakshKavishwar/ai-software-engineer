"use client";

import { useState } from "react";

import {
  Eye,
  EyeOff,
  Lock,
} from "lucide-react";

interface Props {
  value: string;
  onChange: (value: string) => void;
}

export default function PasswordInput({
  value,
  onChange,
}: Props) {
  const [visible, setVisible] =
    useState(false);

  return (
    <div className="relative">

      <Lock
        size={18}
        className="absolute left-4 top-1/2 -translate-y-1/2 text-zinc-400"
      />

      <input
        type={
          visible
            ? "text"
            : "password"
        }
        value={value}
        onChange={(e) =>
          onChange(e.target.value)
        }
        placeholder="Password"
        className="w-full rounded-xl border border-zinc-300 bg-white py-3 pl-12 pr-12 text-zinc-900 outline-none transition focus:border-indigo-500 dark:border-zinc-700 dark:bg-zinc-900 dark:text-white"
      />

      <button
        type="button"
        onClick={() =>
          setVisible(!visible)
        }
        className="absolute right-4 top-1/2 -translate-y-1/2 text-zinc-500"
      >

        {visible ? (
          <EyeOff size={18} />
        ) : (
          <Eye size={18} />
        )}

      </button>

    </div>
  );
}