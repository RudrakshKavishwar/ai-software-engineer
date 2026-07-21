"use client";

import { useState } from "react";

import Link from "next/link";
import { useRouter } from "next/navigation";

import {
  Mail,
  Loader2,
} from "lucide-react";

import { useAuth } from "@/context/AuthContext";

import PasswordInput from "./PasswordInput";
import SocialLogin from "./SocialLogin";

export default function LoginForm() {
  const router = useRouter();

  const { login } = useAuth();

  const [email, setEmail] =
    useState("");

  const [password, setPassword] =
    useState("");

  const [remember, setRemember] =
    useState(true);

  const [loading, setLoading] =
    useState(false);

  const [error, setError] =
    useState("");

  async function handleSubmit(
    e: React.FormEvent
  ) {
    e.preventDefault();

    setError("");

    if (!email.trim()) {
      setError(
        "Email is required."
      );
      return;
    }

    if (!password.trim()) {
      setError(
        "Password is required."
      );
      return;
    }

    setLoading(true);

    const success =
      await login(
        email,
        password
      );

    setLoading(false);

    if (!success) {
      setError(
        "Invalid credentials."
      );
      return;
    }

    router.push("/");
  }

  return (
    <div className="space-y-8">

      <form
        onSubmit={handleSubmit}
        className="space-y-5"
      >

        {/* Email */}

        <div className="relative">

          <Mail
            size={18}
            className="absolute left-4 top-1/2 -translate-y-1/2 text-zinc-400"
          />

          <input
            type="email"
            placeholder="Email Address"
            value={email}
            onChange={(e) =>
              setEmail(
                e.target.value
              )
            }
            className="w-full rounded-xl border border-zinc-300 bg-white py-3 pl-12 pr-4 text-zinc-900 outline-none transition focus:border-indigo-500 dark:border-zinc-700 dark:bg-zinc-900 dark:text-white"
          />

        </div>

        {/* Password */}

        <PasswordInput
          value={password}
          onChange={
            setPassword
          }
        />

        {/* Remember */}

        <div className="flex items-center justify-between">

          <label className="flex items-center gap-3 text-sm">

            <input
              type="checkbox"
              checked={remember}
              onChange={() =>
                setRemember(
                  !remember
                )
              }
            />

            Remember Me

          </label>

          <Link
            href="/forgot-password"
            className="text-sm text-indigo-500 hover:underline"
          >

            Forgot Password?

          </Link>

        </div>

        {error && (

          <div className="rounded-xl border border-red-300 bg-red-100 p-3 text-sm text-red-600 dark:border-red-900 dark:bg-red-950 dark:text-red-300">

            {error}

          </div>

        )}

        {/* Login */}

        <button
          disabled={loading}
          className="flex w-full items-center justify-center rounded-xl bg-indigo-600 py-3 font-semibold text-white transition hover:bg-indigo-500 disabled:opacity-50"
        >

          {loading ? (

            <>

              <Loader2
                size={18}
                className="mr-2 animate-spin"
              />

              Signing In...

            </>

          ) : (

            "Sign In"

          )}

        </button>

      </form>

      <SocialLogin />

      <div className="text-center text-sm text-zinc-500">

        Don't have an account?{" "}

        <Link
          href="/register"
          className="font-semibold text-indigo-500 hover:underline"
        >

          Create Account

        </Link>

      </div>

    </div>
  );
}